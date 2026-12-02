import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-total-parameter-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Amazon Ergo', 'quote': '1.1-trillion-parameter'}


def check(ctx):
    return ctx.require('jeffbezos', r'\b1\.1 trillion parameter mixture-of-experts model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
