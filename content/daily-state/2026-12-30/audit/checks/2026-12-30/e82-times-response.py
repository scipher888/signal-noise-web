import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-times-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'Anthropic declined to tell the New York Times whether or how it used the meetings'}


def check(ctx):
    return ctx.require('wallyrashid', r'declined to tell The New York Times whether or how it used what it learned from the meetings', note='Rashid’s account of the Times reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
