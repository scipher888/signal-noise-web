import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-public-coding-benchmarks', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Amazon Ergo', 'quote': 'public coding tests'}


def check(ctx):
    return ctx.require('amazon', r'four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4\.0, and ProgramBench')


if __name__ == '__main__':
    run_cli(CLAIM, check)
