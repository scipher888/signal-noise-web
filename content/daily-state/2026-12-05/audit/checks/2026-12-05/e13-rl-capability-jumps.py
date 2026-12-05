import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-rl-capability-jumps', 'artifact': 'episode', 'type': 'comparison', 'story': 'Loss as a safety gate', 'quote': 'It misses reinforcement learning, which delivers major capability jumps without moving pretraining loss'}


def check(ctx):
    return ctx.require('anthropic', r'RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss')


if __name__ == '__main__':
    run_cli(CLAIM, check)
