import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-two-years-in-one', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR review', 'quote': 'packing about two years of progress into one'}


def check(ctx):
    return ctx.require('metr', r'benchmark scores .*?roughly two years of historical progress over the last year')


if __name__ == '__main__':
    run_cli(CLAIM, check)
