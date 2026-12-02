import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-single-desk-gpu-camp', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open-weight AI', 'quote': 'One camp is stripping memory and wasted tokens out of specialized models so researchers can work on a single desk GPU'}


def check(ctx):
    q = ctx.find('pocketrl', r'reduce memory use for training a 7B model by 84%')
    return ctx.need('pocketrl', q, 'A memory reduction in one project does not establish a coordinated camp or show that token savings enabled single-GPU operation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
