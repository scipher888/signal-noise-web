import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e165-river-team-size-cost', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'four engineers train a two point six six trillion parameter sparse model for roughly seven and a half million dollars'}


def check(ctx):
    q = ctx.find('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate')
    return ctx.fail('river', q, 'The figure is a market-rate compute estimate; the standalone wording presents it as actual spend.') if q else ctx.need('river', None, 'Verify the cost basis before checking this bundle of claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
