import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-secondary-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'aggregator account Kalshi AI relayed a secondary Semafor report'}


def check(ctx):
    return ctx.require('kalshiai', r'Aggregator account relaying a secondary Semafor report', r'@KalshiAI:.*Semafor reports')


if __name__ == '__main__':
    run_cli(CLAIM, check)
