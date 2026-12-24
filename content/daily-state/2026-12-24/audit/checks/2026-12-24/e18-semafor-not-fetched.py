import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-semafor-not-fetched', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal AI agency', 'quote': "not directly fetched in today's material"}


def check(ctx):
    return ctx.require('kalshiai', r'underlying Semafor article not separately fetched')


if __name__ == '__main__':
    run_cli(CLAIM, check)
