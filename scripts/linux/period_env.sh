# Source this file in bash inside the Linux PERIOD environment.
_PERIOD_REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
export ROOT_DIR="${PERIOD_ROOT:-${ROOT_DIR:-$_PERIOD_REPO/third_party/PERIOD}}"
export PATH="$ROOT_DIR/clang+llvm/bin:$ROOT_DIR/tool/SVF/Release-build/bin:$PATH"
export LD_LIBRARY_PATH="$ROOT_DIR/clang+llvm/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LLVM_DIR="$ROOT_DIR/clang+llvm/lib/cmake/llvm"
export LLVM_COMPILER=clang
unset _PERIOD_REPO
