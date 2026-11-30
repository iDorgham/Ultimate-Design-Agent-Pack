#!/usr/bin/env python3
"""Run local pack QA and save UTF-8 logs under ignored release-artifacts/qa."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    ('pack', ('scripts/check_pack.py',)),
    ('release-contracts', ('scripts/check_release.py',)),
    ('unit-tests', ('-m', 'unittest', 'discover', '-s', 'tests', '-v')),
    ('evaluation', ('-m', 'unittest', 'discover', '-s', 'evaluation', '-p', 'test_*.py', '-v')),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'release-artifacts' / 'qa')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
    for name, arguments in CHECKS:
        command = [sys.executable, *arguments]
        print(f'Running {name}...', flush=True)
        try:
            completed = subprocess.run(command, cwd=ROOT, env=environment,
                                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            output = completed.stdout.decode('utf-8', errors='replace')
            code = completed.returncode
        except OSError as exc:
            output, code = str(exc), 1
        log = args.output / (name + '.txt')
        log.write_text(output, encoding='utf-8')
        results.append({'check': name, 'returncode': code, 'log': str(log.resolve())})
        print('\n'.join(output.rstrip().splitlines()[-5:]), flush=True)
    summary = {'python': sys.version, 'platform': sys.platform, 'results': results,
               'passed': all(result['returncode'] == 0 for result in results)}
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    print('QA: ' + ('PASS' if summary['passed'] else 'FAIL'), flush=True)
    return 0 if summary['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
