import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Episode framing', 'quote': 'Monday, December twenty-eighth, twenty twenty-six'}


def check(ctx):
    return ctx.require('framing', r'/2026-12-28/audit/sources/2026-12-28/', note='December 28, 2026 falls on Monday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
