import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-historical-yardsticks', 'artifact': 'episode', 'type': 'number', 'story': 'Frontier AI yardsticks', 'quote': 'a few years ago, you looked at two numbers: how many chips went into pretraining, and how low next-word prediction error dropped'}


def check(ctx):
    q = ctx.find('anthropic', r'loss is still a far better metric for model capabilities than total training compute')
    return ctx.need('anthropic', q, 'The source discusses compute and loss but does not establish historical reliance on exactly two measures or equate compute with chip count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
