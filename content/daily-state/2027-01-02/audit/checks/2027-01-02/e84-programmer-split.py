import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-programmer-split', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': 'programmers remain split between craft anxiety and excitement over bigger builds'}


def check(ctx):
    return ctx.require('simonw', r'This has exposed a split between two groups', r'This group does not delight at the idea of agents writing most of the code for them', r'Coding agents let me take on more ambitious projects')


if __name__ == '__main__':
    run_cli(CLAIM, check)
