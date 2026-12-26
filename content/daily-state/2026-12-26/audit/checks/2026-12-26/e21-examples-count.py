import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-examples-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude protein data', 'quote': 'ninety-one supervised examples'}


def check(ctx):
    return ctx.require('metr2', r'removed 91 examples from a supervised learning dataset')


if __name__ == '__main__':
    run_cli(CLAIM, check)
