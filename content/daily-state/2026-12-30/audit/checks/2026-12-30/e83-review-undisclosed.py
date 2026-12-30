import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-review-undisclosed', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude constitution', 'quote': "has not said whether it reviewed Navon's writings"}


def check(ctx):
    return ctx.require('wallyrashid', r'the company has not said whether anyone there read what he had written about killing civilians')


if __name__ == '__main__':
    run_cli(CLAIM, check)
