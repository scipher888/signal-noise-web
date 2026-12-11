import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-buy-time', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'To buy time'}


def check(ctx):
    return ctx.require('anthropic', r'delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
