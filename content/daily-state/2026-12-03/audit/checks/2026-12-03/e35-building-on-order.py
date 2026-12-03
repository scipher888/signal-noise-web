import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-building-on-order', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal statement', 'quote': "building on June's Executive Order 14412"}


def check(ctx):
    return ctx.require('pqc', r'In June, President Trump signed Executive Order 14412\b.*to accelerate', r'the Administration has further accelerated this effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
