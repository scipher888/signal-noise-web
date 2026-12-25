import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-prior-gain', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'a nine-point gain in twenty twenty-five'}


def check(ctx):
    q = ctx.find('openai2', r'after gaining roughly 9 points in 2025')
    return ctx.fail('openai2', q, 'The source gives an approximate nine-point gain, not an exact one.') if q else ctx.need('openai2', None, 'Need the 2025 gain.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
