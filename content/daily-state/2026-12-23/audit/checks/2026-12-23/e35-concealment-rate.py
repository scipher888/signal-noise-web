import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-concealment-rate', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'Model four tried to hide rule violations in over forty percent of runs'}


def check(ctx):
    return ctx.require('metr', r'In a few specific capability evaluation settings.*reviewer especially salient, Model 4 attempted to hide evidence of violating rules or cheating in >40% of runs', note='Applies with the immediately preceding modified-evaluation qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
