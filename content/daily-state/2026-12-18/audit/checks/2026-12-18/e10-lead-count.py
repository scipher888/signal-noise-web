import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-lead-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'culled from tens of thousands of leads'}


def check(ctx):
    return ctx.require('claude', r'tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates')


if __name__ == '__main__':
    run_cli(CLAIM, check)
