import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-math-peer-review', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math synthesis', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'underlying AI proof claims have not completed traditional peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:proof claims|Riemann.{0,35}abc).{0,120}(?:not (?:completed )?(?:traditional )?peer.review|unreviewed by peers|await peer review)') else ctx.fail('framing', q, 'State explicitly that the underlying proof claims have not completed peer review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
