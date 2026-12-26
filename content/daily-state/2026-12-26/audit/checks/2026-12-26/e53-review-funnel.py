import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-review-funnel', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': "Mowshowitz highlighted Anthropic's review funnel"}


def check(ctx):
    return ctx.require('metr', r'The process starts out with about 8 billion judgments per month', r'Humans look at about 1200 transcripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
