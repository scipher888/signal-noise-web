import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-viral-post', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ramp audit', 'quote': 'viral Polymarket Money X post'}


def check(ctx):
    return ctx.need('polymarketmoney', ctx.find('polymarketmoney', r'@PolymarketMoney:'), 'No impression, sharing, or other reach data establish virality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
