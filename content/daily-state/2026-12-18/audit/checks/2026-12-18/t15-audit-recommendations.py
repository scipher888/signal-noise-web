import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-audit-recommendations', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI benchmark audit', 'quote': 'urging teams to read traces and run task-specific evaluations'}


def check(ctx):
    return ctx.require('gpt63', r'we recommend spending an hour reading a handful of traces before trusting a benchmark', r'you.ll opt to build task-specific product evals instead')


if __name__ == '__main__':
    run_cli(CLAIM, check)
