import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-epoch-vending', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'Epoch AI rating twelve of nineteen reviewed benchmarks as flawed, including Vending-Bench 2'}


def check(ctx):
    return ctx.require('gpt63', r'Epoch AI audits public AI benchmarks', r'All 19\s+Flawed 12\s+Verified 7', r'Vending-Bench 2\s+Flawed\s+Oct 21, 2026', r'Source: Epoch AI Benchmark Reviews')


if __name__ == '__main__':
    run_cli(CLAIM, check)
