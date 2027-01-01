import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-river-intro', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'River AI releasing an open-weight model'}


def check(ctx):
    return ctx.require('river', r'Today we are releasing River-1-Base, a 2\.66-trillion-parameter open-weight foundation model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
