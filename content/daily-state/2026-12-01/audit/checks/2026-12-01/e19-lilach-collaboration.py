import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-lilach-collaboration', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multiplayer AI', 'quote': 'With collaborator Lilach Mollick, he maps four ways firms try to go multiplayer'}


def check(ctx):
    return ctx.require('mollick', r'My wife and collaborator,\s*Dr\.?\s*Lilach Mollick, and I think we have a way of helping people understand how multiplayer might work', r'That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system')


if __name__ == '__main__':
    run_cli(CLAIM, check)
