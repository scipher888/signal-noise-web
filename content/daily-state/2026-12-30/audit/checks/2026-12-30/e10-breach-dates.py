import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-breach-dates', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind intrusion', 'quote': 'on December twenty-fourth and twenty-fifth'}


def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion')


if __name__ == '__main__':
    run_cli(CLAIM, check)
