import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-detected-errors', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'caught twenty-three of thirty planted prescription errors'}


def check(ctx):
    return ctx.require('kimmonismus', r'caught 23 of 30 deliberately planted prescription errors')


if __name__ == '__main__':
    run_cli(CLAIM, check)
