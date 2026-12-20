import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-unverified-search', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'unverified X search'}


def check(ctx):
    return ctx.require('texhnogatsby', r'Independent X user; self-reported search count not independently audited')


if __name__ == '__main__':
    run_cli(CLAIM, check)
