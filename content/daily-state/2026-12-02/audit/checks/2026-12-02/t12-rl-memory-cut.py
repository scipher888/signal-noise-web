import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-rl-memory-cut', 'artifact': 'takeaways', 'type': 'number', 'story': 'PocketRL', 'quote': 'PocketRL cuts reinforcement-learning memory use by 84 percent'}


def check(ctx):
    return ctx.require('pocketrl', r'We introduce PocketRL, a low-cost, memory-efficient RLVR code base', r'reduce memory use for training a 7B model by 84%', note='The 84% figure applies to the reported 7B RLVR setup, not reinforcement learning in general.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
