import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-prinz-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'commentator prinz drew over twelve hundred likes inferring a four-week internal cadence and claiming recent math results took an internal model just hours'}


def check(ctx):
    q = ctx.find('deredleritt3r', r'just a few hours of thinking by OpenAI.s latest internal model')
    return ctx.need('deredleritt3r', q, 'The post contains the inferences but no visible like count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
