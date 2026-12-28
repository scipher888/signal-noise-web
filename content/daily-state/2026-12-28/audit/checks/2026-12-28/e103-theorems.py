import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-theorems', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'four thousand one hundred thirty-nine intermediate theorems'}


def check(ctx):
    return ctx.require('riemann', r'drawn from 4,139 intermediate theorems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
