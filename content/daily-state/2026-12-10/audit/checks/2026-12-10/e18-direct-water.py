import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-direct-water', 'artifact': 'episode', 'type': 'number', 'story': 'Median query', 'quote': 'Direct water consumed at the data center is two thousandths of a milliliter'}


def check(ctx):
    return ctx.require('openai', r'Water consumed at the data center:', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
