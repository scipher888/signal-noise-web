import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-openai-gain', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'a 22-point jump on its internal capability index'}


def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The source says about 22 points and specifies the top score and year.') if q else ctx.need('openai2', None, 'Need the reported gain.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
