import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-monitors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'until state-funded monitors certify safety'}


def check(ctx):
    return ctx.require('four', r'until they implement.*third-party funded by the states to certify that they are [“\x22]safe')


if __name__ == '__main__':
    run_cli(CLAIM, check)
