import argparse
import json
import sys
from .decoder import parse_line


def main():
    parser = argparse.ArgumentParser(description='Decode V2 CAN frames to JSON Lines')
    parser.add_argument('frames', nargs='*', help='ID#DATA; read stdin when omitted')
    args = parser.parse_args()
    failed = False
    for line in args.frames or sys.stdin:
        if not line.strip():
            continue
        try:
            print(json.dumps(parse_line(line), allow_nan=False))
        except ValueError as exc:
            print(f'{line.strip()}: {exc}', file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
