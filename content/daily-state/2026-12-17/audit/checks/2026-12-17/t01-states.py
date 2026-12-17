import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-states', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI safety lawsuit', 'quote': 'Four U.S. states'}


def check(ctx):
    return ctx.require('four2', r'attorneys general of Rhode Island, Kentucky, New Hampshire and New Mexico')


if __name__ == '__main__':
    run_cli(CLAIM, check)
