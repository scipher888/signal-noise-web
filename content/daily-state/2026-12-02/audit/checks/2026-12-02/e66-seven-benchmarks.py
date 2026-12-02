import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-seven-benchmarks', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'all seven benchmarks it tested'}


def check(ctx):
    return ctx.require('amazon', r'At launch, we tested it on four public coding benchmarks.*our three internal FMR-Bench benchmarks', r'all seven coding benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
