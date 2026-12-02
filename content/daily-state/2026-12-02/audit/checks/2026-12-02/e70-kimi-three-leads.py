import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-kimi-three-leads', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ergo', 'quote': "China's Kimi K3.1 Pro leads on DeepSWE, Terminal-Bench 4.0, and ProgramBench"}


def check(ctx):
    q = ctx.find('amazon', r'four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4\.0, and ProgramBench')
    return ctx.need('amazon', q, 'The public test list does not identify Kimi or the winner of any row.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
