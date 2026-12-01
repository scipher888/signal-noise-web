import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-mollick-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'AI Productivity', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis')
    if not ctx.art_has(r'\b(?:Mollick (?:says|writes|reports) (?:he )?(?:keeps hearing|hears|heard|has heard|was told)|executives (?:tell|told) Mollick|(?:author|executive|self)[ -]reported (?:observations|accounts|anecdotes)|Mollick.s (?:anecdotal accounts|conversations with executives))\b'):
        return ctx.fail('framing', q, 'Identify the productivity observations as executive accounts reported by Mollick.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
