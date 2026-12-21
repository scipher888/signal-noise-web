import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-benchmark-count', 'artifact': 'episode', 'type': 'number', 'story': 'Weight-space programming', 'quote': 'across four reasoning benchmarks'}


def check(ctx):
    return ctx.require('weight', r'evaluate WSP against GRPO.*across language models and four reasoning benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
