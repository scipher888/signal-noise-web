import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-bfl-olmo-gap', 'artifact': 'episode', 'type': 'attribution', 'story': 'FLUNG 8B', 'quote': 'Black Forest Labs notes candidly that FLUNG still trails seven billion parameter autoregressive models like OLMo 3 trained on six times more data'}


def check(ctx):
    return ctx.require('bfl', r'compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B\d*, our model still trails behind on most benchmarks', r'OLMo 3 7B6\s*6\.1T\s*1(?=92\.6)', r'FLUNG 8B \(64 steps\) / \+ES\s*1T\s*2/4\.8', note='The comparison is about six times the estimated tokens seen during training, not necessarily six times as much unique data.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
