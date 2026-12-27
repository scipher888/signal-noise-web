import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-commoditizing-complement', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia strategy', 'quote': 'it is commoditizing its complement'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Nvidia wants a diverse computing ecosystem'), 'This is an economic interpretation of the strategy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
