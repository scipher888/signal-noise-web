import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-four-person-us-team', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'a four-person American team'}


def check(ctx):
    return ctx.require('river', r'Built end-to-end by a team of 4', r'Developed in the United States, River-1-Base', note='American describes where the work took place, not individual citizenship.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
