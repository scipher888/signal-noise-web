import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-mollick-skills-catch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Skills', 'quote': 'Mollick notes a catch: as models improve, detailed tactical recipes lose leverage'}


def check(ctx):
    return ctx.require('mollick', r'as models get better, skills start to have less influence over the AI', r'As models get smarter and tasks get longer, the AI uses fragments of a skill, or skips it entirely')


if __name__ == '__main__':
    run_cli(CLAIM, check)
