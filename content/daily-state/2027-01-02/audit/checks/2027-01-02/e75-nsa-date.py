import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-nsa-date', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'December thirtieth NSA warnings'}


def check(ctx):
    return ctx.require('simonw', r'On December 30th we finally got some more detail from the NSA,.*should be migrated to PQC on an accelerated timeline')


if __name__ == '__main__':
    run_cli(CLAIM, check)
