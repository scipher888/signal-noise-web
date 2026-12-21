import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-income-labels', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'over a quarter lack income labels'}


def check(ctx):
    return ctx.require('a16z', r'more than a quarter of households have an unknown income status')


if __name__ == '__main__':
    run_cli(CLAIM, check)
