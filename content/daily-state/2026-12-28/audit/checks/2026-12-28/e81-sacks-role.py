import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-sacks-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'White House AI czar David Sacks'}


def check(ctx):
    return ctx.require('natesilver538', r'You are the AI czar David', r'quoting David Sacks \(@DavidSacks\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
