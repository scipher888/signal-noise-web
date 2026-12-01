import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-newsletter-byline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multiplayer AI', 'quote': 'On his One Useful Thing newsletter, Mollick writes'}


def check(ctx):
    return ctx.require('mollick', r'The Organizational AI Gap - by Ethan Mollick', r'\bOne Useful Thing\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
