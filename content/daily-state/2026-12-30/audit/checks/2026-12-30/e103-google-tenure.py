import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-google-tenure', 'artifact': 'episode', 'type': 'number', 'story': 'Discovery Loop', 'quote': 'twenty-seven years at Google'}


def check(ctx):
    return ctx.require('jeff', r'I spent 27 years at Google')


if __name__ == '__main__':
    run_cli(CLAIM, check)
