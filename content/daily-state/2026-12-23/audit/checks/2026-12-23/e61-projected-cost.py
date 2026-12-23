import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-projected-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'halving projected costs toward fifty million dollars'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'half.*\$50 million without.*sensor', r'would cost about \$50 million if our sensors reach their projected performance, and around \$200 million with sensors that have already been demonstrated', 'The $50 million estimate depends on projected sensor performance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
