import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-marcus', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Gary Marcus questioned trusting Claude with lethal authority'}


def check(ctx):
    return ctx.require('anthropic2', r'Gary Marcus called the post .disturbing,. suggesting Graczyk would give Claude a power he.d deny governments')


if __name__ == '__main__':
    run_cli(CLAIM, check)
