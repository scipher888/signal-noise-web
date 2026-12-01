import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-single-player-thesis', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multiplayer AI', 'quote': 'Ethan Mollick argues that AI remains a single-player product inside multiplayer firms'}


def check(ctx):
    return ctx.require('emollick', r'I wrote about the biggest gap in using AI in firms: it is primarily a single-player experience in a world of organizations that are built around groups of people working together')


if __name__ == '__main__':
    run_cli(CLAIM, check)
