import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e144-closing-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily briefing', 'quote': 'Monday, December 14th'}


def check(ctx):
    return ctx.require('framing', r'Monday, December 14(?:th)?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
