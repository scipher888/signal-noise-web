import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-epoch-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI benchmark audit', 'quote': 'twelve of nineteen reviewed benchmarks are flawed'}


def check(ctx):
    return ctx.require('gpt63', r'Here are some popular benchmarks they.ve reviewed', r'All 19\s+Flawed 12\s+Verified 7', note='Counts the displayed subset, which excludes entries marked Not enough info.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
