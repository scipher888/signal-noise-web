import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-bisect', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'bisect batch merges to quarantine broken edits'}


def check(ctx):
    return ctx.require('iohk_charles', r'Cells merges every member and validates the combined tree', r'it splits the batch and tries again until the bad cell is isolated')


if __name__ == '__main__':
    run_cli(CLAIM, check)
