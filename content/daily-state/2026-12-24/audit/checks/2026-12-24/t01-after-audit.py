import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-after-audit', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': "Following METR's Anthropic audit"}


def check(ctx):
    return ctx.require('metr', r'Today, METR released their reports on the state of alignment and control at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
