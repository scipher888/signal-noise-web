import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-us-rank-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ergo', 'quote': 'Ergo ranks first among American open-weight coding models across all seven benchmarks it tested'}


def check(ctx):
    return ctx.require('amazon', r'Among U\.S\. open weight models, Ergo ranks first on all seven coding benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
