import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-rl-necessity', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'real capability gains still require reinforcement learning'}


def check(ctx):
    q = ctx.find('weight', r'we evaluate WSP against GRPO under a matched protocol across language models and four reasoning benchmarks')
    return ctx.fail('weight', q, 'The bounded comparison cannot establish that reinforcement learning is necessary for all genuine capability gains.') if q else ctx.need('weight', None, 'Need evidence for the universal necessity claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
