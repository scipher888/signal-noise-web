import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-polymarket-breakdown', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': 'Polymarket Money broke down as thirty-four flaws for DeepSeek versus ten for OpenAI and eight for Anthropic'}


def check(ctx):
    return ctx.require('polymarketmoney', r'@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a \$1,000 test, compared with 10 for OpenAI and 8 for Anthropic', note='Aggregator’s figures; not independently verified counts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
