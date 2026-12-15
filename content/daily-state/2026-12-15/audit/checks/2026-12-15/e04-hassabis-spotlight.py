import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-hassabis-spotlight', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'Demis Hassabis spotlighting a post-human simulation where only Gemini 4 Neon organized survivor watches'}


def check(ctx):
    return ctx.require('framing', r'Demis Hassabis spotlights .Silent Earth. post-human simulation where only Gemini 4 Neon organizes survivor watches')


if __name__ == '__main__':
    run_cli(CLAIM, check)
