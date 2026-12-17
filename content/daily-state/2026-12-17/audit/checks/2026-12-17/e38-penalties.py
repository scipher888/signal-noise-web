import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-penalties', 'artifact': 'episode', 'type': 'number', 'story': 'Four-state lawsuit', 'quote': 'Seeking zero financial penalties'}


def check(ctx):
    return ctx.require('four2', r'seeks no financial penalties')


if __name__ == '__main__':
    run_cli(CLAIM, check)
