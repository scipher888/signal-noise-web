import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-metr-news-summary', 'artifact': 'episode', 'type': 'objection', 'story': 'METR audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent news summary of METR.s two reports')
    return ctx.ok('framing', q) if ctx.art_has(r'The Verge (?:highlighted|reported|summarized|covered)|The Verge.s (?:coverage|summary|reporting)') else ctx.fail('framing', q, 'Distinguish The Verge’s reporting from METR’s original findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
