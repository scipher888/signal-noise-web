import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-entirely-offline', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Offline Ergo', 'quote': 'running completely offline'}


def check(ctx):
    return ctx.require('open', r'ran\s+Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline')


if __name__ == '__main__':
    run_cli(CLAIM, check)
