import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-marks-disagreement', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': "Anthropic's Samuel Marks moderately disagreed with METR while conceding Anthropic struggles to track internal Claude activity"}


def check(ctx):
    return ctx.require('metr2', r'Anthropic’s scalable oversight lead Samuel Marks said he .moderately disagree\[s\]. with METR’s findings', r'Anthropic’s internal use of Claude.*very difficult to understand what’s going on', r'Anthropic does too!')


if __name__ == '__main__':
    run_cli(CLAIM, check)
