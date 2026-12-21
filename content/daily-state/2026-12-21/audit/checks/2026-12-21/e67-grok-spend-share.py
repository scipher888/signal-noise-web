import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-grok-spend-share', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'Grok averages fifty-four dollars across zero point two percent of payers'}


def check(ctx):
    q = ctx.find('a16z', r'Grok has a bare 0\.2% of paying households')
    p = ctx.find('a16z2', r'Grok: \$54\b')
    m = ctx.find('a16z2', r'Average monthly spend per paying household')
    return ctx.ok('a16z', q, 'Monthly payer average (a16z2): ' + m + ' ' + p) if q and p and m else ctx.need('a16z', q, 'Need both the payer share and monthly average.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
