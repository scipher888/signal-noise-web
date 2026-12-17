import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-lawsuit', 'artifact': 'episode', 'type': 'number', 'story': 'Four-state lawsuit', 'quote': 'four U.S. states suing major labs to pause high-risk AI'}


def check(ctx):
    return ctx.require('cnnbrk', r'Four states sue major AI companies.*to block "high-risk" models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
