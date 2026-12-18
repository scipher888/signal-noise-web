import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-catalog-size', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'an open catalog of several hundred candidate discoveries in molecular biology'}


def check(ctx):
    return ctx.require('claude', r'molecular biology team.*tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates as Claude Conjectures: an open catalog')


if __name__ == '__main__':
    run_cli(CLAIM, check)
