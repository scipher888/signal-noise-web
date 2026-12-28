import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-pushed-disable', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'he pushed to disable it upon learning of it'}


def check(ctx):
    return ctx.require('claude', r'did push for them to be turned off as soon as I learned about them today')


if __name__ == '__main__':
    run_cli(CLAIM, check)
