import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-possible-leaks', 'artifact': 'episode', 'type': 'objection', 'story': 'Requesty benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'4 flagged possible git-history answer leaks on 1214')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:4|four)[^.!?]{0,85}(?:possible|potential|suspected)[^.!?]{0,55}(?:leaks?|leakage)') else ctx.fail('framing', q, 'Disclose four flagged possible answer leaks, not confirmed leaks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
