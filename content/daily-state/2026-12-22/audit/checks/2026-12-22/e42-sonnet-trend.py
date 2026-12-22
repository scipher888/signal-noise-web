import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-sonnet-trend', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'swyx argued Sonnet trails trend'}


def check(ctx):
    return ctx.require('swyx', r'sonnet however, is well below trend')


if __name__ == '__main__':
    run_cli(CLAIM, check)
