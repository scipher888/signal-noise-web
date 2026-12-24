import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-security-boundary', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'inside their security boundary'}


def check(ctx):
    return ctx.require('metr', r'as root.*(?:inside|within).*security boundary')


if __name__ == '__main__':
    run_cli(CLAIM, check)
