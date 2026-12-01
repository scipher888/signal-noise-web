import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-september-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Shared Skills', 'quote': 'By September'}


def check(ctx):
    return ctx.require('mollick', r'By September, both were advising people to cut instructions back')


if __name__ == '__main__':
    run_cli(CLAIM, check)
