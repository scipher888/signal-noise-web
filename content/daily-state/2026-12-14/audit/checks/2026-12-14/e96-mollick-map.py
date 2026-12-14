import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-mollick-map', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'Wharton professor Ethan Mollick mapped AI concepts across all one thousand twelve NAICS industries'}


def check(ctx):
    return ctx.require('emollick', r'Wharton professor', r'@emollick:', r'I had GPT-6\.3 Astra go through 1,012 NAICS industries.*imagine ways they could be transformed with AI', note='Mollick commissioned the mapping; Astra generated the ideas.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
