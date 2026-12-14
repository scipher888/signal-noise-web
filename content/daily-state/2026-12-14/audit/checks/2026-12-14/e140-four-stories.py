import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-four-stories', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'all four stories'}


def check(ctx):
    q = ctx.find('framing', r'^STORY: Video game lures stall autonomous AI cyberattackers in AWS tests')
    return ctx.need('framing', q, 'Confirm the complete set of distinct story headings and their coverage; a first-match helper does not count headings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
