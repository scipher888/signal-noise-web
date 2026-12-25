import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-house-vote', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia pivot', 'quote': 'a three hundred thirty-one to zero House vote'}


def check(ctx):
    return ctx.require('nvidia', r'on a 331-0 House vote after unanimous Senate passage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
