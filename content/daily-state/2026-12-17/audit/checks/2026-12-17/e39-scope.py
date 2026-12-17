import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'no limits on non-high-risk AI'}


def check(ctx):
    return ctx.require('four2', r'nor any restraint of non-High-Risk AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
