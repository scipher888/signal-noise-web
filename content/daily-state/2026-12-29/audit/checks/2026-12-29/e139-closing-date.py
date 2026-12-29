import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-closing-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'the Daily State of AI for Tuesday, December twenty-ninth'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Tuesday, December 29\b', note='The story scan does not supply the episode title and weekday together.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
