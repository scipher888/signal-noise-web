import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-development-slowdown', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': 'even if it slows models'}


def check(ctx):
    return ctx.require('darioamodei', r'greatly ramp up our investment in security, even if it slows down model development', note='Refers to development pace, not inference speed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
