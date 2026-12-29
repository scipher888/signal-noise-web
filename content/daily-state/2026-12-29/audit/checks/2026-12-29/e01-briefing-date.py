import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-briefing-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Tuesday, December twenty-ninth, twenty twenty-six'}


def check(ctx):
    return ctx.require('steinegger', r'Tuesday,? December 29, 2026', note='The dateline does not state the weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
