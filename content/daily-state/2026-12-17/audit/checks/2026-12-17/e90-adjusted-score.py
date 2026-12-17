import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-adjusted-score', 'artifact': 'episode', 'type': 'number', 'story': 'Requesty benchmark', 'quote': 'excluding four tasks flagged for possible git-history leaks drops 1214 to eighty-four point five percent'}


def check(ctx):
    return ctx.require('deepseek', r'for example by finding the reference change in git history', r'1214 had 4 flagged tasks', r'Without them, 1214 solves 84\.5%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
