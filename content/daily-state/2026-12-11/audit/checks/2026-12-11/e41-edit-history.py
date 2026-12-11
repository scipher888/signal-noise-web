import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-edit-history', 'artifact': 'episode', 'type': 'attribution', 'story': 'Model Seven evaluation', 'quote': 'another agent checked the edit history'}


def check(ctx):
    return ctx.require('asad0801', r'another agent that could see the log.s edit history, noticed changes that didn.t fit, and asked')


if __name__ == '__main__':
    run_cli(CLAIM, check)
