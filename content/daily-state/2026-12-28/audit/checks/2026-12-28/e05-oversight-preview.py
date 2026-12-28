import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-oversight-preview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': "an Anthropic researcher's deleted posts sparking a Washington oversight clash"}


def check(ctx):
    return ctx.require('framing', r'Anthropic Engineer.s Deleted Posts Fuel Sacks and Silver Oversight Debate')


if __name__ == '__main__':
    run_cli(CLAIM, check)
