import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-passage-rate', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind oversight agent', 'quote': 'nearly ninety-nine percent smooth passage'}


def check(ctx):
    return ctx.require('deepmind', r'let nearly 99% of actions across Google’s live internal workflows pass uninterrupted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
