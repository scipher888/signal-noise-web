import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-near-miss', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'require near-miss reporting'}


def check(ctx):
    return ctx.require('four2', r'reporting all safety incidents and "near misses" to the monitor and to the public')


if __name__ == '__main__':
    run_cli(CLAIM, check)
