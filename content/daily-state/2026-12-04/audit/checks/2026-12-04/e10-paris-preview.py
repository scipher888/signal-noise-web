import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-paris-preview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'from Paris, Mistral previewed Mistral Crash Dynamics'}


def check(ctx):
    return ctx.require('mistral', r'announcing Mistral Crash Dynamics, aka Crashtral', r'(?:announc\w*|preview\w*).*from Paris|from Paris.*(?:announc\w*|preview\w*)', note='The announcement location must be sourced.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
