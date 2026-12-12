import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-persistent-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Persistent mode', 'quote': 'costing three times as much as maximum effort'}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra scores 63 in this mode, between xhigh and max, at 3x the cost of max', note='Measured in the Artificial Analysis evaluation, not a universal price multiplier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
