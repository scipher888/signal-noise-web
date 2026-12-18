import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-epoch-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI benchmark audit', 'quote': "citing Epoch AI's rating that twelve of nineteen reviewed benchmarks are flawed"}


def check(ctx):
    return ctx.require('gpt63', r'Epoch AI audits public AI benchmarks', r'Here are some popular benchmarks they.ve reviewed', r'All 19\s+Flawed 12\s+Verified 7', r'Source: Epoch AI Benchmark Reviews')


if __name__ == '__main__':
    run_cli(CLAIM, check)
