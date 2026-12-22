import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-hartford', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Eric Hartford swore off Claude'}


def check(ctx):
    return ctx.require('quixiai', r'I wouldn.t use Claude again even if they were paying me to use it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
