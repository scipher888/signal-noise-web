import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-sift-role', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude title sharing', 'quote': 'fraud vendor Sift'}


def check(ctx):
    return ctx.require('closed', r'third-party fraud prevention platform, Sift')


if __name__ == '__main__':
    run_cli(CLAIM, check)
