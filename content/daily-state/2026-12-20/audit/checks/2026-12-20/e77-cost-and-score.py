import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-cost-and-score', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'costing four point three times more for zero point seven four extra index points'}


def check(ctx):
    return ctx.require('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', note='4.3 times the price, not 4.3 times the price in addition to the baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
