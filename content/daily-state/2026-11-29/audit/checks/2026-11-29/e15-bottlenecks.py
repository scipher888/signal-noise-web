import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-bottlenecks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic audit', 'quote': 'with no clear bottlenecks'}


def check(ctx):
    return ctx.require('uk', r'the group found no clear bottlenecks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
