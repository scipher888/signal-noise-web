import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-wednesday-edition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Wednesday'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI.*(?:for Wednesday|Wednesday, December 9)', note='Publication weekday must refer to the edition, not the story announcements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
