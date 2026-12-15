import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-total-runs', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'Across twenty-one runs'}


def check(ctx):
    return ctx.require('silent', r'21 runs total')


if __name__ == '__main__':
    run_cli(CLAIM, check)
