import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-four-quadrants', 'artifact': 'episode', 'type': 'number', 'story': 'Multiplayer AI', 'quote': 'four ways firms try to go multiplayer'}


def check(ctx):
    return ctx.require('mollick', r'That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system')


if __name__ == '__main__':
    run_cli(CLAIM, check)
