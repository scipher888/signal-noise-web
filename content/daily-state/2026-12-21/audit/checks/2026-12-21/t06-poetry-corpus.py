import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-poetry-corpus', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'on poetry'}


def check(ctx):
    return ctx.require('openai', r'trained a small 600k parameter language model on their poetry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
