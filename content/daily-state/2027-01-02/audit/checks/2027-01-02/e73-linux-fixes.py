import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-linux-fixes', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'Linux security fixes rising five hundred percent'}


def check(ctx):
    return ctx.require('simonw', r'Security fixes in Linux are up 500% for the year')


if __name__ == '__main__':
    run_cli(CLAIM, check)
