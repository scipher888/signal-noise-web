import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-fifteen-models', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'fifteen models'}


def check(ctx):
    return ctx.require('claude', r'2,175 live API evaluations across 145 enterprise prompts, 12 business areas, and 15 closed-weight and open-source models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
