import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-price', 'artifact': 'takeaways', 'type': 'number', 'story': 'Offline Ergo demo', 'quote': '$499 Costco laptop'}


def check(ctx):
    return ctx.require('open', r'I bought it new on sale at Costco for \$499')


if __name__ == '__main__':
    run_cli(CLAIM, check)
