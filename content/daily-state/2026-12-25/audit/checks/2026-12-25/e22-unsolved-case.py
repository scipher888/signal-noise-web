import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-unsolved-case', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'unsolved newborn genome'}


def check(ctx):
    return ctx.require('kimmonismus', r'genetic variant in a newborn whose case had remained unsolved')


if __name__ == '__main__':
    run_cli(CLAIM, check)
