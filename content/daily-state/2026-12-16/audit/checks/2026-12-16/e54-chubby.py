import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-chubby', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent scaling', 'quote': 'Chubby points to the three point eight hour figure as recursive self-improvement in practice'}


def check(ctx):
    return ctx.require('kimmonismus', r'what recursive self-improvement looks like in practice, have a look at these numbers', r'In October, those agents needed 3\.8 hours to get through as much work as in all of March, Anthropic estimates')


if __name__ == '__main__':
    run_cli(CLAIM, check)
