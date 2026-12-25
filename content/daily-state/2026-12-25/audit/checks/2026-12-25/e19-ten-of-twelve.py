import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-ten-of-twelve', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'ten of twelve suites'}


def check(ctx):
    return ctx.require('gemini42', r'led 10 of 12 benchmarks at peak effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
