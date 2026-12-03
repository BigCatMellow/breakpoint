"""Build and run original offline marker tests; never loads game or vendor code."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sanitize', action='store_true',
                        help='Enable GCC address and undefined-behavior sanitizers')
    args = parser.parse_args()
    compiler = shutil.which('g++')
    if compiler is None:
        parser.exit(1, 'g++ not available; no software was installed.\n')
    root = Path(__file__).resolve().parents[2]
    with tempfile.TemporaryDirectory(prefix='breakpoint-marker-tests-') as temp:
        binary = Path(temp) / 'marker-core-test'
        flags = ['-std=c++17', '-Wall', '-Wextra', '-Werror', '-pedantic']
        if args.sanitize:
            flags += ['-fsanitize=address,undefined', '-fno-omit-frame-pointer', '-g']
        subprocess.run([compiler, *flags, '-I', str(root / 'src/markers'),
                        str(root / 'tests/markers/timed_markers_test.cpp'),
                        '-o', str(binary)], check=True)
        subprocess.run([str(binary)], check=True)


if __name__ == '__main__':
    main()
