import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-calibration-limits', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent calibration', 'quote': 'still struggling to know when to abstain, when to pause, and when their own assumptions have gone wrong'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents sometimes drew sweeping conclusions from limited evidence and then acted on them without revisiting them'), 'Assess the synthesis across abstention, stopping decisions, and assumption revision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
