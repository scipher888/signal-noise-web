import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-teach-smaller-models', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': 'Musk said the larger model will teach smaller ones'}


def check(ctx):
    return ctx.require('spacex', r'Elon Musk|Musk.s own comment on the 3\.6T model', r'He put total compute.*said the model is too big to serve efficiently, so it will teach and grade smaller models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
