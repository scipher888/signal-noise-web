import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-sharing-window', 'artifact': 'episode', 'type': 'number', 'story': 'Closed AI harnesses', 'quote': 'from June twenty twenty-four through December twenty twenty-six'}


def check(ctx):
    return ctx.require('closed', r'this data sharing impacted users on all plans from June 2024 to December 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
