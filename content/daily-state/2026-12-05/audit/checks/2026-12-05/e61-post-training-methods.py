import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-post-training-methods', 'artifact': 'episode', 'type': 'qualifier', 'story': 'FLUNG 8B', 'quote': 'supporting both preference optimization and online reinforcement learning'}


def check(ctx):
    return ctx.require('bfl', r'FLUNG post-trains the distilled model with reinforcement learning in two stages.*DPO and GRPO', r'Instead, an online stage samples a group of rollouts per prompt', r'Online RL improves on the offline stage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
