import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-rule-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'barring outside users from researching pre-training, data, tokenizers, architecture, optimizers, and scaling while exempting internal staff'}


def check(ctx):
    return ctx.require('ant', r'users cannot use the model to study key areas of AI development', r'pre-training, training data, tokenizers, model design, optimizers, and scaling', r'Anthropic.s own staff can still use it to build newer models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
