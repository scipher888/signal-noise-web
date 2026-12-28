import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-opt-out', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'no official opt-out toggle exists'}


def check(ctx):
    return ctx.require('bobopig57', r'no official toggle to disable Umber Finch itself', note='Specifically for Umber Finch, not general usage statistics.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
