#!/usr/bin/env python3
#20261203_kpopmodder: Assemble responsibility-specific byte fragments without changing HOI4 syntax or load paths.
"""Build only the explicitly listed runtime files; no parsing or reformatting."""

import argparse
from pathlib import Path
import sys

from runtime_sources.assembler import assemble as assemble_sources


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'src/runtime_manifest.json'
#20261203_kpopmodder: Bind the CLI's repository settings to the assembler while retaining isolated fixture overrides.
def assemble():
    return assemble_sources(ROOT, MANIFEST)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='Check tracked outputs without writing (default)')
    mode.add_argument('--write', action='store_true', help='Regenerate explicitly listed runtime outputs')
    args = parser.parse_args()
    try:
        # Read and validate every input before modifying any output.
        outputs, count = assemble()
        changed = [(name, path, data) for name, path, data in outputs
                   if not path.is_file() or path.read_bytes() != data]
        if args.write:
            for name, path, data in changed:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                print('WROTE ' + name)
        else:
            for name, _, _ in changed:
                print('STALE ' + name, file=sys.stderr)
        print(f'{len(outputs)} outputs, {count} fragments, {len(changed)} '
              + ('regenerated' if args.write else 'stale'))
        return 0 if args.write or not changed else 1
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Build failed: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
