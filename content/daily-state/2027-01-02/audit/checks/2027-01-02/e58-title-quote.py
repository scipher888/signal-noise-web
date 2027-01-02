import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-title-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'Willison review', 'quote': 'the year of tools in a loop'}


def check(ctx):
    return ctx.require('simonw2', r'which I.m calling "The year of tools in a loop"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
