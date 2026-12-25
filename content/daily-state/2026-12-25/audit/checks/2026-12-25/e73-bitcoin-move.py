import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-bitcoin-move', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': 'bitcoin seven percent'}


def check(ctx):
    return ctx.require('anthropic', r'bitcoin gained roughly 7%', note='Reported as an approximation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
