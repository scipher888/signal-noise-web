import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-free-duration', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'two months of free Claude Max access'}


def check(ctx):
    return ctx.require('anthropic', r'two months of a free Claude Max account')


if __name__ == '__main__':
    run_cli(CLAIM, check)
