import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-company-benchmarks', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Amazon Ergo', 'quote': 'company-reported benchmarks'}


def check(ctx):
    return ctx.require('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')


if __name__ == '__main__':
    run_cli(CLAIM, check)
