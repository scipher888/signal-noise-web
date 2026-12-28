import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-baseline', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'twenty-two point four five percent'}


def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to')


if __name__ == '__main__':
    run_cli(CLAIM, check)
