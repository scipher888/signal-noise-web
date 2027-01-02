import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-annual-review', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'developer Simon Willison published his annual review'}


def check(ctx):
    return ctx.require('simonw2', r'Independent developer and AI commentator \(Simon Willison\); links to his own annual synthesis post', r'Every year I attempt to summarize everything that happened')


if __name__ == '__main__':
    run_cli(CLAIM, check)
