# Third-party provenance

## PERIOD

- Authors: Cheng Wen et al.; implementation maintained by `wcventure`.
- Repository: https://github.com/wcventure/PERIOD
- Starting commit: `cb8deb9a176e5bb292d70d46557dd61dc0e98069`
- License: MIT; copyright (c) 2022 Cheng Wen.
- Preserved license: [licenses/PERIOD-MIT.txt](licenses/PERIOD-MIT.txt).
- Source acquisition: `python scripts/fetch_upstream.py`.
- Local location: `third_party/PERIOD/` (excluded from the group repository).
- Archived adaptations include IPC-compatible PERIOD and Serial candidate drivers. See [patch provenance](src/patches/teammate-ipc-compat/README.md), [Serial archive provenance](docs/table1-final/driver-provenance/README.md), and [modification records](docs/upstream-modifications.csv). Exact source provenance must be read per batch; a fixed starting commit is not proof of paper-artifact equivalence.

The commit is a fixed starting reference verified during repository setup. It is
not asserted to be the exact submission-time artifact used by the authors.

Do not edit downloaded source without recording the affected paths and reasons
in `docs/upstream-modifications.csv` and saving a reproducible patch in `src/patches/`.
Preserve upstream notices when redistributing any original or modified source.
LLVM, SVF, WLLVM and benchmark dependencies may have separate licenses. Record
their versions and licenses when they are actually downloaded or incorporated.

The original research paper remains the authors' work. Refer to its official URL;
do not assume the code's MIT license also licenses the paper or course handout.
