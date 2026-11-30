import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-voxel', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'SeluneCraft, a playable voxel game'}


def check(ctx):
    return ctx.require('iohk_charles', r'SelûneCraft is a playable Survival and Creative voxel game')


if __name__ == '__main__':
    run_cli(CLAIM, check)
