import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-aa-credit', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'credit Artificial Analysis for curating scores'}


def check(ctx):
    return ctx.require('gpt63', r'Artificial Analysis does valuable work by curating these numbers in one place')


if __name__ == '__main__':
    run_cli(CLAIM, check)
