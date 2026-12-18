import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-audit-authors', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI benchmark audit', 'quote': 'An audit by Hamel Husain and Antaripa Saha'}


def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'we chose benchmarks we knew would be good sports about us auditing them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
