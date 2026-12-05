import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-olmo-gap-and-budget', 'artifact': 'episode', 'type': 'comparison', 'story': 'FLUNG 8B', 'quote': 'FLUNG still trails seven billion parameter autoregressive models like OLMo 3 trained on six times more data'}


def check(ctx):
    q = ctx.find('bfl', r'compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B\d*, our model still trails behind on most benchmarks')
    a = ctx.find('bfl', r'OLMo 3 7B6\s*6\.1T\s*1(?=92\.6)')
    b = ctx.find('bfl', r'FLUNG 8B \(64 steps\) / \+ES\s*1T\s*2/4\.8')
    if not (q and a and b):
        return ctx.need('bfl', q, 'Verify both table budgets and the benchmark comparison.')
    return ctx.ok('bfl', q, 'Table 1 estimates 6.1T versus 1T tokens seen during training, about six times as many; the gap is on most benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
