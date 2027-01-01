import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-american-team', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'American team'}


def check(ctx):
    return ctx.require('river', r'Developed in the United States, River-1-Base', note='Supports US development location only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
