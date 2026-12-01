import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-google-team-count', 'artifact': 'episode', 'type': 'number', 'story': 'AI Teammates', 'quote': 'placing an AI teammate on more than twenty real teams'}


def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams')


if __name__ == '__main__':
    run_cli(CLAIM, check)
