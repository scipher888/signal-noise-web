import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-employee-count', 'artifact': 'episode', 'type': 'number', 'story': 'Multiplayer AI', 'quote': 'ten thousand employees'}


def check(ctx):
    return ctx.require('mollick', r'a company where 10,000 people each have a powerful AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
