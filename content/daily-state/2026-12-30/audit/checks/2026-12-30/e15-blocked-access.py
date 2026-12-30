import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-blocked-access', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Google says security teams blocked access'}


def check(ctx):
    return ctx.require('deepmind', r'Our security teams blocked the attacker.s access to the testing environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
