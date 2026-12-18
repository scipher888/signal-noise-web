import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-reviewed-subset', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI benchmark audit', 'quote': 'reviewed benchmarks'}


def check(ctx):
    return ctx.require('gpt63', r'Here are some popular benchmarks they.ve reviewed', r'Source: Epoch AI Benchmark Reviews', r'Excludes entries marked Not enough info')


if __name__ == '__main__':
    run_cli(CLAIM, check)
