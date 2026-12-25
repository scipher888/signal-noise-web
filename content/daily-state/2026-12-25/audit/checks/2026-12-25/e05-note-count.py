import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-note-count', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': 'two hundred twenty-two Claude-authored cryptography notes'}


def check(ctx):
    return ctx.require('anthropic', r'containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
