import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-math-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': 'automated math proofs risk eroding conceptual insight and open science'}


def check(ctx):
    return ctx.require('simonw', r'primary goal of conceptual understanding and insight', r'Forgetting this in the world of AI may turn the tool against the primary goal', r'incentives may now be pointing.*reverse centuries of traditions of open science')


if __name__ == '__main__':
    run_cli(CLAIM, check)
