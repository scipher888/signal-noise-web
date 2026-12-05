import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-token-budget', 'artifact': 'episode', 'type': 'number', 'story': 'FLUNG 8B', 'quote': 'roughly one trillion open-source tokens'}


def check(ctx):
    return ctx.require('bfl', r'train an 8B language flow model.*on roughly 1T tokens of open-source data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
