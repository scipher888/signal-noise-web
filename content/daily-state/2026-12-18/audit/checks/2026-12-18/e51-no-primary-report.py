import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-no-primary-report', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'no primary report was opened to verify that run'}


def check(ctx):
    return ctx.require('luminabench', r'claim lacks an opened primary Vending Bench 2 report in today.s bundle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
