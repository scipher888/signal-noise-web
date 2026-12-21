import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-grok-tier-price', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': "Grok's fifty-four-dollar luxury tier"}


def check(ctx):
    q = ctx.find('a16z2', r'Grok: \$54\b')
    p = ctx.find('a16z2', r'Average monthly spend per paying household')
    return ctx.fail('a16z2', q, p + ': this is an average, not a luxury-tier price.') if q and p else ctx.need('a16z2', q, 'Need the price category as well as the amount.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
