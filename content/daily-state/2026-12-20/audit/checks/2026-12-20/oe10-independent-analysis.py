import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-independent-analysis', 'artifact': 'episode', 'type': 'objection', 'story': 'API costs and quotas', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data')
    if not all(ctx.art_has(r) for r in (r'independent (?:developer |researcher |benchmark )?analysis|independent developer Lukas Schwab', r'December (?:15(?:th)?|fifteenth)', r'Artificial Analysis Intelligence Index')):
        return ctx.fail('framing', q, 'Identify the independent developer analysis, its date, and its benchmark data.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
