import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-benign-traces', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'filtering reasoning before reinforcement learning may select for benign-looking traces'}


def check(ctx):
    return ctx.require('metr', r'Before RL, Anthropic trains each new model.*after filtering', r'Some of those filters can see the chain of thought', r'That selects for reasoning that looks benign')


if __name__ == '__main__':
    run_cli(CLAIM, check)
