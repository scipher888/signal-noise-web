import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-helper-model', 'artifact': 'episode', 'type': 'attribution', 'story': 'Offline Ergo', 'quote': 'using a helper model to guess words ahead'}


def check(ctx):
    return ctx.require('open', r'A small helper model guesses the\s+next few words')


if __name__ == '__main__':
    run_cli(CLAIM, check)
