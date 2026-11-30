import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-painted-screen', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'the model sees a freshly painted screen of those windows'}


def check(ctx):
    return ctx.require('bottega', r'What the model\s+sees is a screen of those apps. windows', r'first request carries the screen, every window painted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
