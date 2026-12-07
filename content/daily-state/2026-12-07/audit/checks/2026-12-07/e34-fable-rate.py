import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-fable-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'Claude Fable 5.2 did so twenty-nine point seven percent'}


def check(ctx):
    return ctx.require('claude', r'Claude Fable 5\.2 did so in 29\.7%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
