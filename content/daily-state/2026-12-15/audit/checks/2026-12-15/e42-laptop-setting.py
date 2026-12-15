import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-laptop-setting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'on a solar-backed basement laptop on Starlink failover'}


def check(ctx):
    return ctx.require('silent', r'laptop sat in a Kyiv basement shelter on solar power, battery backup, and Starlink failover')


if __name__ == '__main__':
    run_cli(CLAIM, check)
