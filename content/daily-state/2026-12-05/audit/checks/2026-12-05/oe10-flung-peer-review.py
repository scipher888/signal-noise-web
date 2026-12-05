import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-flung-peer-review', 'artifact': 'episode', 'type': 'objection', 'story': 'FLUNG 8B', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'FLUNG 8B release; not independently peer-reviewed')
    p = r'\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,160}\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b|\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b[^.!?]{0,160}\b(?:FLUNG|Black Forest Labs|BFL)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Say explicitly that FLUNG has not been independently peer reviewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
