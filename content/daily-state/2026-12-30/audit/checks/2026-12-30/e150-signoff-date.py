import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e150-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'the Daily State of AI for Wednesday, December thirtieth'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Wednesday, December 30\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
