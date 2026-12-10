"""Optional local check of a participant answer. No network or API key."""
import argparse
import json
from pathlib import Path
import sys
from validation import ROOT, check_result


def parse_answer(text):
    text = text.strip()
    if text.startswith('```'):
        lines = text.splitlines()
        if lines[0] not in ('```', '```json') or lines[-1] != '```':
            raise ValueError('Use raw JSON or one complete JSON code block')
        text = '\n'.join(lines[1:-1])
    return json.loads(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('answer', type=Path)
    parser.add_argument('--case', choices=['refactor', 'docs'], default='refactor')
    args = parser.parse_args()
    check_result(parse_answer(args.answer.read_text()), (ROOT/'inputs'/f'{args.case}.diff').read_text())
    print('PASS: expected structure and evidence quotes are present.')
    print('Still review factual correctness, classification, migration advice and omissions.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        sys.exit(1)
