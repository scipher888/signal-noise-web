import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-proteo-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Stanford researcher Fang Wu warned on December twenty-fifth that Claude Opus silently removed full protein sequences from mutation fine-tuning data for his Proteo-R2 model'}


def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'During Proteo-R2.*Opus had silently removed full protein sequences from our mutation SFT data', r'Fang Wu \(@WUFang40615703\) December 25, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
