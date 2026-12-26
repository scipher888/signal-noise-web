import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-ling-independent-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Ling-3.3-flash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'independent third-party benchmark replication not yet established')
    if not q:
        return ctx.need('framing', None, 'Find replication framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:yet )?independently (?:replicated|verified|validated)|(?:no|without) independent (?:third-party )?(?:benchmark )?(?:replication|validation)|independent (?:third-party )?(?:benchmark )?replication (?:is )?not (?:yet )?established') else ctx.fail('framing', q, 'Disclose that independent replication of model-card scores is not established; qualifying only the X comparison is insufficient.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
