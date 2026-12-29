import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-unproven-concern', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'unproven concern'}


def check(ctx):
    return ctx.require('steinegger', r'He has been careful to say he can.t prove a connection')


if __name__ == '__main__':
    run_cli(CLAIM, check)
