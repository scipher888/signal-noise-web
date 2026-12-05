import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-loss-rl-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic model scaling', 'quote': 'argued pretraining loss misses reinforcement learning gains'}


def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic', r'The arrival of large-scale RL brought large gains in capability.*but almost no change in loss')


if __name__ == '__main__':
    run_cli(CLAIM, check)
