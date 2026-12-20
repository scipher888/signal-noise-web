import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-vals-caveat', 'artifact': 'episode', 'type': 'objection', 'story': 'API costs and quotas', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Vals Index ranks Claude more competitively')
    if not ctx.art_has(r'Vals Index (?:ranks|places) Claude more competitively|Claude (?:is|looks) more competitive (?:on|in) (?:the )?Vals Index'):
        return ctx.fail('framing', q, 'Carry the alternate-index caveat without turning competitiveness into a specific higher rank.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
