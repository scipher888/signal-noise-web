import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-bellamy-cache', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': "David Bellamy's September cache evidence"}


def check(ctx):
    return ctx.require('spacexsi2', r'@DavidRBellamy found local Mac cache records', r'Bellamy.s Sept 11 beacon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
