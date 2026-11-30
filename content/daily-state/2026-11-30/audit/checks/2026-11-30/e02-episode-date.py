import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Monday, November 30th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Monday,?\s+(?:November 30(?:th)?,? 2026|30 November 2026)', note='A date embedded in a URL is not a dated episode statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
