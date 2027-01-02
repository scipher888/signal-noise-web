import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-api-fees', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'tens of thousands in API fees'}


def check(ctx):
    return ctx.require('simonw', r'I would have racked up at least \$25,000 in API charges over the course of 2026', note='Counterfactual estimate, not an actual bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
