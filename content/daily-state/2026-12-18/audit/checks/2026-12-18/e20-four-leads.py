import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-four-leads', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Conjectures', 'quote': 'Anthropic reports early in-house validation for four leads'}


def check(ctx):
    return ctx.require('claude', r'begun testing some of the conjectures in our own lab', r'We have preliminary evidence supporting four of them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
