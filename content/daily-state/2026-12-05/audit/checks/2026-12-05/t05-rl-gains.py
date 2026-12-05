import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-rl-gains', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'Anthropic model scaling', 'quote': 'pretraining loss misses reinforcement learning gains'}


def check(ctx):
    return ctx.require('anthropic', r'RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss', note='Despite its label, this is a testable statement about what pretraining loss measures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
