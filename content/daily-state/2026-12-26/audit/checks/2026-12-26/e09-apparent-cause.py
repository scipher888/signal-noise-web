import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-apparent-cause', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude protein data', 'quote': 'apparently over biosafety concerns'}


def check(ctx):
    return ctx.require('opus2', r'silently removed full protein sequences.*apparently over biosafety concerns')


if __name__ == '__main__':
    run_cli(CLAIM, check)
