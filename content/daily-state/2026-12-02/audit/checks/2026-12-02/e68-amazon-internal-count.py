import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-amazon-internal-count', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'three internal Amazon benchmarks'}


def check(ctx):
    return ctx.require('amazon', r'our three internal FMR-Bench benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
