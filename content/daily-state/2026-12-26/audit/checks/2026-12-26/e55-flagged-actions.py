import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-flagged-actions', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'flags fifteen to twenty-five million actions'}


def check(ctx):
    return ctx.require('metr2', r'per month and flagged ~15[–-]25M actions as suspicious')


if __name__ == '__main__':
    run_cli(CLAIM, check)
