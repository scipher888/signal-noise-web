import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-ram', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'serves read-only snapshots from a RAM disk'}


def check(ctx):
    return ctx.require('selune', r'projects read-only 0444 snapshots into tmpfs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
