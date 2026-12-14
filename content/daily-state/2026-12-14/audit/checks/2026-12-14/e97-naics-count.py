import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-naics-count', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': 'all one thousand twelve NAICS industries'}


def check(ctx):
    return ctx.require('emollick', r'(?:all|every one of the) 1,012 NAICS industries', note='Mollick gives the count but does not explicitly establish exhaustive coverage of the classification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
