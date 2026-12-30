import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-dated-breach', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'an attacker breached a standalone cloud testing environment on December twenty-fourth and twenty-fifth'}


def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
