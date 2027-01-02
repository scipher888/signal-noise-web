import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-chinese-models', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus', 'quote': 'Switching to open Chinese models'}


def check(ctx):
    return ctx.require('starplatinum_', r'switches to Chinese open-weight models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
