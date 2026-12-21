import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'EIM1 incident', 'quote': 'six-hundred-thousand-parameter language model'}


def check(ctx):
    return ctx.require('openai', r'\b600k parameter language model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
