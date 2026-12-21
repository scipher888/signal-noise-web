import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-study-design', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'a new arXiv study by Kuiye Ding and co-authors compared weight-space programming against GRPO reinforcement learning across four reasoning benchmarks'}


def check(ctx):
    return ctx.require('weight', r'arXiv:2612\.25872', r'Submitted on 16 Dec 2026', r'Authors:Kuiye Ding, Zhen Huang, Han Chen, Ying Zhang, Lu Qin, Hanchen Wang', r'we evaluate WSP against GRPO under a matched protocol across language models and four reasoning benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
