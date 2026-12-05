import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-bending-yardsticks', 'artifact': 'episode', 'type': 'opinion', 'story': 'Frontier AI yardsticks', 'quote': 'Today, both yardsticks are bending out of shape.'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'loss is still a far better metric for model capabilities than total training compute'), 'Editorial metaphor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
