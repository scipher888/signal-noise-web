import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-method-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Requesty benchmark', 'quote': 'Requesty stresses this is a single-run vendor test on its own Go repository across differing serving dates'}


def check(ctx):
    return ctx.require('deepseek', r'One run per model', r'real changes to our own Go backend', r'Most leaderboard rows were run between October and early December', r'serving and prices can change over time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
