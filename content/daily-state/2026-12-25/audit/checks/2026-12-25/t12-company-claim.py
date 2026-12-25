import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-company-claim', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'a company-reported claim'}


def check(ctx):
    return ctx.require('openai2', r'This is a company-reported claim of faster progress, not independently verified proof')


if __name__ == '__main__':
    run_cli(CLAIM, check)
