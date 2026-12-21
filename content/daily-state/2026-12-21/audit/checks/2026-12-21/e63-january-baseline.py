import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-january-baseline', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': "more than double January's share"}


def check(ctx):
    return ctx.require('a16z', r'more than 2x what it was at the beginning of the year')


if __name__ == '__main__':
    run_cli(CLAIM, check)
