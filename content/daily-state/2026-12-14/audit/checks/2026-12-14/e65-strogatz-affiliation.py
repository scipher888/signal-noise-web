import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-strogatz-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Cornell mathematician Steven Strogatz'}


def check(ctx):
    return ctx.require('mtslive', r'Cornell mathematician Steven Strogatz says')


if __name__ == '__main__':
    run_cli(CLAIM, check)
