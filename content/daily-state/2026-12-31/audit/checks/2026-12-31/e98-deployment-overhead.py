import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-deployment-overhead', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ramp audit', 'quote': 'adding technical overhead that may not suit every organization'}


def check(ctx):
    return ctx.require('ramp', r'This setup comes with additional costs and technical overhead and may not work for everyone')


if __name__ == '__main__':
    run_cli(CLAIM, check)
