#!/usr/bin/env python3
"""Build and run a bounded, fully archived Table 1 pilot (Python 3.6+)."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from validate_reorder3_ipc import OBSERVER, protected_ast

REPO = Path(__file__).resolve().parents[2]


def period_root():
    override = os.environ.get('PERIOD_ROOT') or os.environ.get('ROOT_DIR')
    return Path(override).resolve() if override else (REPO / 'third_party/PERIOD')


def work_dir(subdir, env_var=None):
    if env_var and os.environ.get(env_var):
        return Path(os.environ[env_var]).resolve()
    base = os.environ.get('PERIOD_WORK_DIR')
    root = Path(base).resolve() if base else (REPO / 'tmp/period-runs')
    return root / subdir


def upstream_commit():
    if re.fullmatch(r'[0-9a-f]{40}', ROOT.name):
        return ROOT.name
    return json.loads((REPO / 'config/upstream.json').read_text(encoding='utf-8'))['commit']


ROOT = period_root()
EXPECTED = {'CVE-2016-7911': 'SEGV', 'CVE-2016-9806': 'double-free',
            'CVE-2017-15265': 'heap-use-after-free'}


def validate_config(config):
    if set(config['subjects']) != set(EXPECTED) or len(config['subjects']) != 3:
        raise ValueError('Pilot requires exactly the three reviewed CVE subjects')
    for key, expected in [('depth', 5), ('schedule_budget', 10000), ('attempts_per_subject', 3),
                          ('child_timeout_seconds', 5), ('outer_timeout_seconds', 120)]:
        if type(config.get(key)) is not int or config[key] != expected:
            raise ValueError('Configuration differs from reviewed pilot: ' + key)
    if config.get('interactive') is not False or config.get('mode') != 'period-ipc-compatible':
        raise ValueError('Only noninteractive PERIOD compatibility pilot is reviewed')
    if config.get('status') != 'pilot-not-formal':
        raise ValueError('This entry point is for pilot runs only')
    if not re.fullmatch(r'[a-z0-9-]+', config['experiment_id']):
        raise ValueError('Unexpected experiment ID')


def parse_search(text, errors):
    """Read all required metrics; incomplete output is an explicit failed check."""
    result = {}
    if 'End Testing!' not in text or 'Candidate IPC ABI: size=24008' not in text:
        return result, 'incomplete_search'
    patterns = [('schedules', r'^Round\s+\d+\s+(\d+)'),
                ('error_schedules', r'Total Error Interleavings:\s*(\d+)'),
                ('timeouts', r'Total Timeouts Interleavings:\s*(\d+)'),
                ('first_bug_schedule', r'Errors/000001_(\d+)_')]
    for key, pattern in patterns:
        match = re.search(pattern, text, re.M)
        if not match:
            return result, 'missing_metric_' + key
        result[key] = int(match.group(1))
    match = re.search(r'^Time\s+\S+\s+(\d+):(\d+):([\d.]+)', text, re.M)
    if not match:
        return result, 'missing_tool_time'
    h, m, s = match.groups()
    result['tool_elapsed_seconds'] = 3600 * int(h) + 60 * int(m) + float(s)
    if result['error_schedules'] != len(errors) or not errors or result['timeouts']:
        return result, 'missing_failure_or_count_mismatch_or_child_timeout'
    indices = [int(p.name.split('_')[1]) for p in errors]
    if min(indices) != result['first_bug_schedule'] or max(indices) > result['schedules']:
        return result, 'failure_schedule_index_mismatch'
    result['effective_depth_confirmed'] = 'bugDepth: 5' in text
    if not result['effective_depth_confirmed']:
        return result, 'effective_depth_not_confirmed'
    return result, None


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True) + '\n', encoding='utf-8')


def environment():
    env = os.environ.copy()
    env.update(ROOT_DIR=str(ROOT), LC_ALL='C.UTF-8', PYTHONUNBUFFERED='1',
               PYTHONDONTWRITEBYTECODE='1')
    env['PATH'] = ':'.join([str(ROOT / 'clang+llvm/bin'), str(ROOT / 'tool/SVF/Release-build/bin'), env['PATH']])
    env['LD_LIBRARY_PATH'] = str(ROOT / 'clang+llvm/lib')
    return env


def execute(command, cwd, env, label, timeout):
    save(cwd / (label + '.command.json'), {'argv': command, 'cwd': str(cwd),
         'timeout_seconds': timeout, 'start_utc': datetime.now(timezone.utc).isoformat(),
         'environment': {k: env[k] for k in ['ROOT_DIR', 'PATH', 'LD_LIBRARY_PATH', 'LC_ALL',
                            'Con_PATH', 'CS340_TARGET_EXITS'] if k in env}})
    started = time.monotonic()
    with (cwd / (label + '.log')).open('wb') as log:
        child = subprocess.Popen(command, cwd=str(cwd), env=env, stdout=log,
                                 stderr=subprocess.STDOUT, start_new_session=True)
        timed_out = False
        try:
            child.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(child.pid, signal.SIGKILL)
            child.communicate()
    result = {'exit_code': child.returncode, 'outer_timeout': timed_out,
              'wrapper_elapsed_seconds': time.monotonic() - started,
              'end_utc': datetime.now(timezone.utc).isoformat()}
    save(cwd / (label + '.result.json'), result)
    return result


def prepare(config):
    base = work_dir('pilots', 'PERIOD_PILOT_DIR')
    base.mkdir(parents=True, exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix=config['experiment_id'] + '-', dir=str(base)))
    print('Evidence directory: ' + str(output), flush=True)
    save(output / 'config.json', config)
    for name in ['run_table1_pilot.py', 'validate_reorder3_ipc.py']:
        shutil.copy2(str(REPO / 'scripts/linux' / name), str(output / name))
    shutil.copy2(str(REPO / 'licenses/PERIOD-MIT.txt'), str(output / 'LICENSE.PERIOD.txt'))
    (output / 'observe_driver.py').write_text(OBSERVER, encoding='utf-8')
    driver_dir = output / 'driver'
    driver_dir.mkdir()
    original_files = list((ROOT / 'tool/DBDS').glob('*.py'))
    for src in original_files:
        shutil.copy2(str(src), str(driver_dir / src.name))
    patch = REPO / 'src/patches/teammate-ipc-compat/period.diff'
    result = execute(['patch', '--batch', '--fuzz=0', str(driver_dir / 'run_PDS.py'), str(patch)],
                     output, environment(), 'patch', 30)
    if result['exit_code'] or protected_ast((ROOT / 'tool/DBDS/run_PDS.py').read_text(encoding='utf-8')) != protected_ast((driver_dir / 'run_PDS.py').read_text(encoding='utf-8')):
        raise RuntimeError('Patch or protected AST verification failed')
    shutil.copy2(str(patch), str(output / 'period.diff'))
    manifest = {'status': 'preparing', 'upstream_commit': upstream_commit(),
                'kernel': platform.release(), 'python': sys.version,
                'cpu_affinity': sorted(os.sched_getaffinity(0)),
                'driver_sha256': digest(driver_dir / 'run_PDS.py'),
                'protected_ast_unchanged': True, 'targets': {}, 'runs': [],
                'original_hashes': {str(p): digest(p) for p in original_files},
                'runner_sha256': digest(Path(__file__)),
                'patch_sha256': digest(patch),
                'started_utc': datetime.now(timezone.utc).isoformat(),
                'local_git_head': subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', 'HEAD']).decode().strip(),
                'local_git_branch': subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--abbrev-ref', 'HEAD']).decode().strip()}
    save(output / 'manifest.json', manifest)
    probe = execute([sys.executable, str(REPO / 'scripts/linux/probe_deadline.py')],
                    output, environment(), 'deadline-probe', 15)
    if probe['exit_code']:
        raise RuntimeError('Scheduler probe failed')
    versions = subprocess.check_output(['dpkg-query', '-W', 'gcc', 'g++', 'libc6', 'python3', 'python-numpy'], env=environment()).decode()
    versions += subprocess.check_output(['clang', '--version'], env=environment()).decode()
    versions += subprocess.check_output(['gcc', '--version'], env=environment()).decode()
    (output / 'tool-versions.txt').write_text(versions, encoding='utf-8')
    for subject in config['subjects']:
        binary = subject[4:]
        source = ROOT / 'evaluation/ConVul-CVE-Benchmarks' / subject
        build = output / 'build' / subject
        build.mkdir(parents=True)
        for name in [binary + '.cpp', 'build.sh', 'cleanDIR.sh', 'README.md']:
            shutil.copy2(str(source / name), str(build / name))
            manifest['original_hashes'][str(source / name)] = digest(source / name)
        env = environment()
        env['Con_PATH'] = str(build / ('ConConfig.' + binary))
        # Same compilation/analysis flags as upstream build.sh, but a new cwd.
        # No cleanup step is needed or executed in the newly created directory.
        commands = [
            ['clang', '-g', '-emit-llvm', '-c', './' + binary + '.cpp', '-o', binary + '.bc'],
            ['bash', str(ROOT / 'tool/staticAnalysis/staticAnalysis.sh'), binary],
            [str(ROOT / 'tool/staticAnalysis/DBDS-INSTRU/dbds-clang-fast++'), '-g', '-fsanitize=address',
             './' + binary + '.cpp', '-o', binary, '-lpthread', '-ldl']]
        for i, command in enumerate(commands):
            result = execute(command, build, env, 'build-' + str(i + 1), 180)
            if result['exit_code'] or result['outer_timeout']:
                raise RuntimeError('Build failed: ' + str(build))
        dump = subprocess.check_output(['readelf', '--debug-dump=info', str(build / binary)]).decode()
        start = dump.index(': Sched_Info')
        excerpt = dump[start:start + 7000]
        (build / 'target-dwarf.txt').write_text(excerpt, encoding='utf-8')
        for pattern in [r'DW_AT_byte_size\s*:\s*24008', r'DW_AT_count\s*:\s*3964',
                        r'DW_AT_data_member_location:\s*8148', r'DW_AT_data_member_location:\s*16076']:
            if not re.search(pattern, excerpt):
                raise RuntimeError('Unexpected target ABI: ' + subject)
        manifest['targets'][subject] = {name: digest(build / name) for name in
             [binary, binary + '.cpp', 'ConConfig.' + binary, 'mempair.' + binary + '.npz']}
        save(output / 'manifest.json', manifest)
        print('Built and ABI checked: ' + subject, flush=True)
    manifest['frozen_driver_files'] = {str(p.relative_to(output)): digest(p)
                                     for p in driver_dir.glob('*.py')}
    manifest['frozen_driver_files']['observe_driver.py'] = digest(output / 'observe_driver.py')
    runtime_files = ['tool/staticAnalysis/DBDS-INSTRU/llvm-mode/DBDSFunction.cpp',
                     'tool/staticAnalysis/DBDS-INSTRU/dbds-clang-fast++',
                     'tool/staticAnalysis/staticAnalysis.sh']
    manifest['runtime_build_file_hashes'] = {name: digest(ROOT / name) for name in runtime_files}
    manifest['status'] = 'prepared'
    save(output / 'manifest.json', manifest)
    return output


def run_pilot(output, config):
    manifest = json.loads((output / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['status'] != 'prepared':
        raise RuntimeError('Only a fresh prepared directory can run; no overwrite or replacement attempts')
    if digest(Path(__file__)) != manifest['runner_sha256']:
        raise RuntimeError('Runner changed after preparation')
    for name, expected_hash in manifest['frozen_driver_files'].items():
        if digest(output / name) != expected_hash:
            raise RuntimeError('Driver/helper changed after preparation: ' + name)
    manifest['status'] = 'running'
    save(output / 'manifest.json', manifest)
    driver = output / 'driver/run_PDS.py'
    if digest(driver) != manifest['driver_sha256']:
        raise RuntimeError('Driver changed after preparation')
    for round_number in range(1, config['attempts_per_subject'] + 1):
        for subject in config['subjects']:
            binary = subject[4:]
            build = output / 'build' / subject
            attempt = output / 'runs' / subject / ('run-' + str(round_number))
            attempt.mkdir(parents=True)
            record = {'case': subject, 'run': round_number, 'status': 'started'}
            manifest['runs'].append(record)
            save(output / 'manifest.json', manifest)
            dry_run_abort = False
            for stage in ['search', 'replay']:
                cwd = attempt / stage
                cwd.mkdir()
                inputs = [binary, binary + '.cpp', 'ConConfig.' + binary, 'mempair.' + binary + '.npz']
                for name in inputs:
                    if digest(build / name) != manifest['targets'][subject][name]:
                        raise RuntimeError('Build input changed')
                    shutil.copy2(str(build / name), str(cwd / name))
                command = ['unshare', '--ipc', '--fork', sys.executable, '-u', str(output / 'observe_driver.py'),
                           str(driver), '-y', '-d', str(config['depth']), '-f', str(config['schedule_budget']),
                           '-t', str(config['child_timeout_seconds'])]
                if stage == 'replay':
                    errors = sorted((attempt / 'search' / ('out_' + binary + '_1') / 'Errors').glob('*'))
                    if not errors:
                        raise RuntimeError('No saved failure available')
                    shutil.copy2(str(errors[0]), str(cwd / 'failure.schedule'))
                    command += ['-r', 'failure.schedule']
                command += ['./' + binary]
                env = environment()
                env['CS340_TARGET_EXITS'] = str(cwd / 'target-exits.jsonl')
                result = execute(command, cwd, env, stage, config['outer_timeout_seconds'])
                text = re.sub(r'\x1b\[[0-9;]*m', '', (cwd / (stage + '.log')).read_text(encoding='utf-8', errors='replace'))
                issue = None
                if result['outer_timeout'] or result['exit_code']:
                    issue = 'driver_or_outer_timeout'
                elif stage == 'search':
                    errors = sorted((cwd / ('out_' + binary + '_1') / 'Errors').glob('*'))
                    parsed, issue = parse_search(text, errors)
                    result.update(parsed)
                else:
                    exits = [json.loads(line) for line in (cwd / 'target-exits.jsonl').read_text(encoding='utf-8').splitlines()]
                    result['observed_child_exits'] = [r['returncode'] for r in exits]
                    # ASan exits with 1 by default (abort_on_error is not set); an assertion
                    # failure exits with SIGABRT (-6). Both are accepted, but the ASan report
                    # text and expected diagnostic below remain the actual confirmation.
                    last_exit = exits[-1]['returncode'] if exits else None
                    result['last_child_exit'] = last_exit
                    result['replay_exit_confirmed'] = last_exit in (1, -6)
                    expected = EXPECTED[subject]
                    result['expected_diagnostic'] = expected
                    result['diagnostic_confirmed'] = ('Perform Reproduction!' in text and
                        'AddressSanitizer' in text and expected in text and binary in text)
                    if subject == 'CVE-2016-7911':
                        result['near_null_address'] = bool(re.search(r'address 0x0{8,}[0-9a-f]{0,3}\b', text))
                        result['diagnostic_confirmed'] &= result['near_null_address']
                    if not result['diagnostic_confirmed'] or not result['replay_exit_confirmed']:
                        issue = 'replay_not_confirmed'
                # A real target bug can fire during the uncontrolled dry run before
                # any schedule exists. It is an aborted attempt, not a tool error:
                # record it in the denominator, do not replay, do not replace it.
                dry_run_abort = (stage == 'search' and issue == 'incomplete_search'
                                 and 'Perform Dry Run!' in text
                                 and 'Perform DBDS Run' not in text
                                 and 'AddressSanitizer' in text)
                if dry_run_abort:
                    issue = 'dry_run_asan_abort'
                result['validation_issue'] = issue
                save(cwd / (stage + '.result.json'), result)
                record[stage] = result
                if dry_run_abort:
                    record['status'] = 'aborted_at_dry_run'
                else:
                    record['status'] = 'needs_inspection' if issue else ('completed' if stage == 'replay' else 'search_completed')
                save(output / 'manifest.json', manifest)
                print(subject + ' run ' + str(round_number) + ' ' + stage + ': ' + json.dumps(result), flush=True)
                if dry_run_abort:
                    print('Dry-run ASan abort recorded for ' + subject + ' run ' + str(round_number)
                          + '; counts as an attempt, continuing.', flush=True)
                    break
                if issue:
                    raise RuntimeError('Stopped for inspection; preserving attempt: ' + str(attempt))
    manifest['aborted_at_dry_run'] = sum(
        1 for record in manifest['runs'] if record.get('status') == 'aborted_at_dry_run')
    manifest['originals_unchanged'] = all(digest(Path(p)) == h for p, h in manifest['original_hashes'].items())
    manifest['status'] = 'pilot_completed' if manifest['originals_unchanged'] else 'original_changed'
    manifest['ended_utc'] = datetime.now(timezone.utc).isoformat()
    save(output / 'manifest.json', manifest)
    if not manifest['originals_unchanged']:
        raise RuntimeError('Original files changed')
    print('Pilot completed: ' + str(output), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=['prepare', 'run'], required=True)
    parser.add_argument('--directory')
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    config = json.loads((REPO / 'config/table1-cve-pilot.json').read_text(encoding='utf-8'))
    validate_config(config)
    if args.phase == 'prepare':
        prepare(config)
    else:
        if not args.directory:
            parser.error('--directory is required for run')
        output = Path(args.directory).resolve()
        if json.loads((output / 'config.json').read_text(encoding='utf-8')) != config:
            raise RuntimeError('Configuration changed after preparation')
        try:
            run_pilot(output, config)
        except Exception as error:
            manifest = json.loads((output / 'manifest.json').read_text(encoding='utf-8'))
            manifest['status'] = 'stopped_for_inspection'
            manifest['exception'] = type(error).__name__ + ': ' + str(error)
            manifest['originals_unchanged'] = all(digest(Path(p)) == h for p, h in manifest['original_hashes'].items())
            if manifest['runs'] and manifest['runs'][-1]['status'] != 'completed':
                manifest['runs'][-1]['status'] = 'needs_inspection'
            save(output / 'manifest.json', manifest)
            raise


if __name__ == '__main__':
    main()
