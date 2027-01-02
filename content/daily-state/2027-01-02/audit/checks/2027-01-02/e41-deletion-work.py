import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-deletion-work', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Anthropic says it is working with Sift to delete the data'}


def check(ctx):
    return ctx.require('closed', r'The company says it.s working with Sift to delete all this information')


if __name__ == '__main__':
    run_cli(CLAIM, check)
