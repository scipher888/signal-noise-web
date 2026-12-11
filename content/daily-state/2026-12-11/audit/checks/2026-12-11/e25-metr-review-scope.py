import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-metr-review-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR review', 'quote': "METR's eleven-week review of Anthropic's earlier internal models last month"}


def check(ctx):
    return ctx.require('metr', r'November 5, 2026', r'METR staff worked over eleven weeks', r'We include data from Anthropic internal-only models', r'Model 4, which finished training in September–October 2026', note='November is the publication month, not the month in which the review was conducted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
