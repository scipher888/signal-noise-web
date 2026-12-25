import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-no-human-credit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'with no human author'}


def check(ctx):
    return ctx.require('anthropic', r'with no human author on the commit', note='The source describes credit on the commit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
