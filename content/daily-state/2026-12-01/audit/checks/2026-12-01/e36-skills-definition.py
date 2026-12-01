import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-skills-definition', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Skills', 'quote': 'Turning team habits into shared instruction files, called skills'}


def check(ctx):
    return ctx.require('mollick', r'skills, a set of written instructions that an AI opens when a task calls for them', r'teams write down how the work should be done according to existing rules, the result goes into a central library, and then everyone.s AI draws on it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
