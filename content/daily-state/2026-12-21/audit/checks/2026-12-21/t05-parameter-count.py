import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-parameter-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'EIM1 training disclosure', 'quote': 'six-hundred-thousand-parameter'}


def check(ctx):
    return ctx.require('openai', r'\b600k parameter language model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
