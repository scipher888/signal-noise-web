import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-ergo-footprint', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'a six hundred twenty-two gigabyte footprint'}


def check(ctx):
    return ctx.require('open', r'Ergo model, a 622 GB build')


if __name__ == '__main__':
    run_cli(CLAIM, check)
