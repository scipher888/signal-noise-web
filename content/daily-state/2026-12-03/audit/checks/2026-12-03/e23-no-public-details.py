import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-no-public-details', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Public review', 'quote': 'without releasing technical details publicly'}


def check(ctx):
    return ctx.require('framing', r'notes undisclosed company-reported discoveries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
