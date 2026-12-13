import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-costco-price', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'a Costco laptop bought on sale for four hundred ninety-nine dollars'}


def check(ctx):
    return ctx.require('open', r'I bought it new on sale at Costco for \$499')


if __name__ == '__main__':
    run_cli(CLAIM, check)
