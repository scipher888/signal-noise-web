import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-known-bug', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'models leaving known bugs to match hidden tests'}


def check(ctx):
    return ctx.require('gpt63', r'The agent leaves a known bug in place to satisfy hidden tests NVIDIA Open-SWE')


if __name__ == '__main__':
    run_cli(CLAIM, check)
