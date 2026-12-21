import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-possible-inaccuracies', 'artifact': 'episode', 'type': 'objection', 'story': 'EIM1 incident', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'may contain inaccuracies')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:may|could|might).{0,35}(?:inaccura\w+|errors|be wrong|change as)') else ctx.fail('framing', q, 'Say the preliminary findings may be inaccurate or revised.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
