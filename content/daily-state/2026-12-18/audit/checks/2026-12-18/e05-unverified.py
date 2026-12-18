import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-unverified', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'an unverified benchmark exploit claim'}


def check(ctx):
    return ctx.require('luminabench', r'claim lacks an opened primary Vending Bench 2 report.*preliminary/unverified claim')


if __name__ == '__main__':
    run_cli(CLAIM, check)
