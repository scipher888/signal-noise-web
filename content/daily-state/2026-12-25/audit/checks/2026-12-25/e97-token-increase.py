import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-token-increase', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'token use rose three percent'}


def check(ctx):
    q = ctx.find('openai2', r'while median token use rose 3%')
    return ctx.fail('openai2', q, 'The source specifies median token use, not token use generally.') if q else ctx.need('openai2', None, 'Need the token statistic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
