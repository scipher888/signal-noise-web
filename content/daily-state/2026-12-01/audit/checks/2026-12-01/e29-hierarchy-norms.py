import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-hierarchy-norms', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'missed hierarchy norms'}


def check(ctx):
    return ctx.require('mollick', r'it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not')


if __name__ == '__main__':
    run_cli(CLAIM, check)
