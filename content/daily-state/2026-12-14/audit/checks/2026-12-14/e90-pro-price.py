import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-pro-price', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': "ChatGPT Pro's two hundred dollar subscription"}


def check(ctx):
    return ctx.require('semianalysis_', r'ChatGPT Pro 200.s usage limit.*52x the price')


if __name__ == '__main__':
    run_cli(CLAIM, check)
