import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-planted-errors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'planted prescription errors'}


def check(ctx):
    return ctx.require('kimmonismus', r'deliberately planted prescription errors')


if __name__ == '__main__':
    run_cli(CLAIM, check)
