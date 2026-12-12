import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-synthetic-trajectory', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tennis showcase', 'quote': 'Astra mapped a three-dimensional ball path from an AI-generated clip'}


def check(ctx):
    return ctx.require('gpt', r'The model used the sound of each hit and the motion of the ball in an AI-generated video to estimate its path in 3D')


if __name__ == '__main__':
    run_cli(CLAIM, check)
