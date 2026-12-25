import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e164-climb-precision', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'a twenty-two-point climb'}


def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The source qualifies the figure as approximate.') if q else ctx.need('openai2', None, 'Need the reported climb.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
