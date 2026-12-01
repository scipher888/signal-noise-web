import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-google-social-blind-spots', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'a five-month Google study placing an AI teammate on more than twenty real teams revealed sharp social blind spots'}


def check(ctx):
    return ctx.require('mollick', r'These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months', r'it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not')


if __name__ == '__main__':
    run_cli(CLAIM, check)
