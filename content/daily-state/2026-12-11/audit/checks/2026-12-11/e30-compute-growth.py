import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-compute-growth', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR review', 'quote': 'without faster training compute growth'}


def check(ctx):
    return ctx.require('metr', r'We are confident that the acceleration was not due to an acceleration in the scaling of training compute')


if __name__ == '__main__':
    run_cli(CLAIM, check)
