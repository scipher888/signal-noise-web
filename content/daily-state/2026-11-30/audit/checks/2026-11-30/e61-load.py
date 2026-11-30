import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-load', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'To put the stack under load'}


def check(ctx):
    return ctx.require('iohk_charles', r'Put the whole stack under load')


if __name__ == '__main__':
    run_cli(CLAIM, check)
