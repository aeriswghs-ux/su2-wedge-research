"""Check the current release's exact file bytes, using repository-relative paths."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib

ROOT = Path(__file__).resolve().parents[1]


def check_manifest(root, manifest):
    failures = 0
    rows = manifest.read_text(encoding='utf-8').splitlines()
    if not rows:
        raise ValueError('The hash list is empty')
    seen = set()
    for row in rows:
        expected, name = row.split('  ', 1)
        path = PurePosixPath(name)
        if (len(expected) != 64 or any(c not in '0123456789abcdef' for c in expected)
                or path.is_absolute() or '..' in path.parts or '\\' in name
                or ':' in name or name in seen):
            raise ValueError(f'Invalid or duplicate manifest entry: {name}')
        seen.add(name)
        target = (root / name).resolve()
        if not target.is_relative_to(root.resolve()):
            raise ValueError(f'Path leaves the project: {name}')
        status = 'MISSING'
        if target.is_file():
            status = 'OK' if hashlib.sha256(target.read_bytes()).hexdigest() == expected else 'MISMATCH'
        print(f'{status} {name}')
        failures += status != 'OK'
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=ROOT/'integrity/input_files.sha256')
    args = parser.parse_args()
    try:
        failures = check_manifest(ROOT, args.manifest)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Cannot check manifest: {error}\n')
    raise SystemExit(1 if failures else 0)


if __name__ == '__main__':
    main()
