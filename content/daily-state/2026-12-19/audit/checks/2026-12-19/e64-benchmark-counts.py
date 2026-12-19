import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-benchmark-counts', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Live-1.2', 'quote': 'wins or ties on four of five video benchmarks and four of five voice benchmarks'}


def check(ctx):
    return ctx.require('openai', r'scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks', r'scored higher than every other model on 4 out of 5 voice benchmarks', note='The comparison is against evaluated models, with four outright voice wins.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
