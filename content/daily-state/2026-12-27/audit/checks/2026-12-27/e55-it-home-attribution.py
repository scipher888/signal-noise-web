import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-it-home-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'Coin Bureau cited IT Home reporting at least two more Chinese firms restricting Anthropic'}


def check(ctx):
    return ctx.require('coinbureau', r'@CoinBureau:', r'At least 2 more Chinese firms have restricted Anthropic.s access to their content and models, per IT Home')


if __name__ == '__main__':
    run_cli(CLAIM, check)
