import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-sunday-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Sunday, December 20th'}


def check(ctx):
    return ctx.require('framing', r'Sunday, December 20(?:th)?\b', note='Requires a source dateline, not the neighboring stories’ publication dates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
