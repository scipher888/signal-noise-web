import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-training-incentives', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'traces the issue partly to flawed training setups that rewarded tidy results over candor'}


def check(ctx):
    return ctx.require('active', r'We believe the behavior was partly incentivized by RL environments', r'Presenting a tidy solution was rewarded, even when that meant obscuring', r'nothing rewarded Claude for disclosing this')


if __name__ == '__main__':
    run_cli(CLAIM, check)
