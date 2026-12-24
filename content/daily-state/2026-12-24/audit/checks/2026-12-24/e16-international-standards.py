import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-international-standards', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'leading international standards'}


def check(ctx):
    return ctx.require('sama', r'Eventually, this federal agency should lead the development of international standards')


if __name__ == '__main__':
    run_cli(CLAIM, check)
