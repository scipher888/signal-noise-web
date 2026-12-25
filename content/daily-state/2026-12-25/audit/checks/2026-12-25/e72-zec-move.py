import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-zec-move', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': 'ZEC twenty-two percent'}


def check(ctx):
    return ctx.require('anthropic', r'ZEC climbed 22\.27%', note='22.27% rounds to 22% at whole-percent precision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
