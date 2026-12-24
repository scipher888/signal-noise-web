import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-runs-not-models', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'trained over one hundred tiny language models called their daughter'}


def check(ctx):
    q = ctx.find('openai22', r'more than 100 training runs, experimenting with language models')
    return ctx.fail('openai22', q, 'The number counts runs, not distinct models.') if q else ctx.need('openai22', None, 'Need a count with its unit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
