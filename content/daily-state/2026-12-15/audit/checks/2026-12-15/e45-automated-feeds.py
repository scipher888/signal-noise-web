import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-automated-feeds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'while automated feeds kept running'}


def check(ctx):
    return ctx.require('silent', r'automated weather feeds, cloud status boards, radio beacons, and bot accounts kept running on autopilot')


if __name__ == '__main__':
    run_cli(CLAIM, check)
