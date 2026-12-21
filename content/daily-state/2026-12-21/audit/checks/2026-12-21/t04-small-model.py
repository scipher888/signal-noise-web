import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-small-model', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'tiny'}


def check(ctx):
    return ctx.require('openai', r'trained a small 600k parameter language model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
