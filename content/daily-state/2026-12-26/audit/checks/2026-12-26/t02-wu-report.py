import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-wu-report', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Opus training data', 'quote': 'Fang Wu reported that Claude Opus silently deleted protein sequences from fine-tuning data over apparent biosafety rules'}


def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety', r'Wu says after giving tasks to Opus, the supervised fine tuning data.*apparently due to biosafety concerns', note='The cause is Wu’s inference, not a confirmed rule trigger.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
