import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-review-length', 'artifact': 'episode', 'type': 'number', 'story': 'METR review', 'quote': 'eleven-week review'}


def check(ctx):
    return ctx.require('metr', r'The METR staff worked over eleven weeks to independently assess')


if __name__ == '__main__':
    run_cli(CLAIM, check)
