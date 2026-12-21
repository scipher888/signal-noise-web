import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-income-growth', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': 'accelerating penetration in middle- and lower-income tiers'}


def check(ctx):
    q = ctx.find('a16z', r'growth rates for middle-income households, and more recently, lower-income households, have both pulled ahead')
    return ctx.need('a16z', q, 'Pulling ahead in relative growth does not by itself show each tier’s growth rate accelerating over time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
