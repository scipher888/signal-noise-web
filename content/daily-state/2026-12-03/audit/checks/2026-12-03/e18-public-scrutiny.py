import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-public-scrutiny', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Public review', 'quote': 'anyone on earth could try to break the math in public'}


def check(ctx):
    return ctx.require('binji_x', r'the whole world was allowed to attack it all in public', note='Supports this description as binji’s characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
