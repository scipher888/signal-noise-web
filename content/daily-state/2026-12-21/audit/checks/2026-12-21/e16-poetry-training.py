import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-poetry-training', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'the agents trained a six-hundred-thousand-parameter language model on their poetry'}


def check(ctx):
    return ctx.require('openai', r'the agents trained a small 600k parameter language model on their poetry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
