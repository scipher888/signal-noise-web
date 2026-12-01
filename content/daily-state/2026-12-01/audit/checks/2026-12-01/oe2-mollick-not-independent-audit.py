import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-mollick-not-independent-audit', 'artifact': 'episode', 'type': 'objection', 'story': 'Multiplayer AI', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit')
    if not ctx.art_has(r'\b(?:not an independent (?:empirical )?(?:audit|study)|not independently (?:audited|verified|measured)|(?:essay|synthesis) (?:rather than|not) (?:an? )?(?:independent study|independent audit|original empirical study))\b'):
        return ctx.fail('framing', q, 'Distinguish Mollick’s synthesis and cited studies from an independent empirical audit of the organizational claims.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
