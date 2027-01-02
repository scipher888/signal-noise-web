import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-change-count', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review commentary', 'quote': 'thirty thousand changes a day'}


def check(ctx):
    return ctx.require('simonw', r'Anthropic team were merging over 30,000 code changes per day as of September', note='Reported threshold for Anthropic merges, not an exact count of changes shipped.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
