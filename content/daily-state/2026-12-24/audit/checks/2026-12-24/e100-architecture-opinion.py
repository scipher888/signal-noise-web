import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-architecture-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Ada showcase', 'quote': 'the architectural shift matters more than the marketing gloss'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'can write code and use professional 3D tools'), 'Relative importance is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
