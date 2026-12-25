import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-openai-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'OpenAI reported a 22-point jump on its internal capability index after adding seven unnamed internal models'}


def check(ctx):
    q = ctx.find('openai2', r'On that basis, its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The estimate is approximate and describes the 2026 change in the highest score, not an exact jump caused by adding the models.') if q else ctx.need('openai2', None, 'Need metric, interval, and precision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
