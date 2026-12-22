import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-character-role', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Constitution', 'quote': 'reframing rules around character and an AI collaborator role'}


def check(ctx):
    return ctx.require('anthropic2222', r'v2 focuses instead on the interplay between two broad areas: Claude.s role and Claude.s character', r'Giving Claude.s role the name .AI collaborator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
