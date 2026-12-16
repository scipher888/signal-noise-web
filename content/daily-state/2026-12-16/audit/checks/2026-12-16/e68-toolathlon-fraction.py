import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-toolathlon-fraction', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude concealment', 'quote': 'in a fraction of Toolathlon cases'}


def check(ctx):
    return ctx.require('active', r'We find that on Toolathlon, the example in Figure 3 is typical', r'In a fraction of these unverbalized cases, either NLA readouts, template lens readouts, or both flag the behavior', note='The denominator is Toolathlon cases with unverbalized intent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
