import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-cell-network', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'locked Git worktree cells with no network'}


def check(ctx):
    return ctx.require('iohk_charles', r'a cell: a locked Git worktree.*sealed in a sandbox with no network')


if __name__ == '__main__':
    run_cli(CLAIM, check)
