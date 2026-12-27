import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-training-run-estimate', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'a three point six trillion looped run on two hundred twenty thousand GB300s in twenty days'}


def check(ctx):
    return ctx.require('spacex', r'SpaceX can train a 3\.6T looped.*on 220,000 Nvidia GB300 chips in about 20 days', note='Attributed estimate; about 20 days, not an observed duration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
