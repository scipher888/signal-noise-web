import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-unaligned-weights', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'unaligned base weights'}


def check(ctx):
    return ctx.require('river', r'River-1-Base is a pure base model', r'before instruction tuning or RL', note='Unaligned here means not post-trained, not that alignment was empirically tested.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
