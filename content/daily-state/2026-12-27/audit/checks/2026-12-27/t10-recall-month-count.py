import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-recall-month-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Open-model frontier gap', 'quote': '28.5 months'}


def check(ctx):
    return ctx.require('open', r'SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo')


if __name__ == '__main__':
    run_cli(CLAIM, check)
