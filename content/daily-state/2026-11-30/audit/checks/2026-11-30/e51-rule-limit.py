import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-rule-limit', 'artifact': 'episode', 'type': 'number', 'story': 'Selune', 'quote': 'up to four thousand tokens of owner-pinned rules'}


def check(ctx):
    return ctx.support_or_contradict('selune', r'owner-pinned Tier 0 rules \(up to 4,?000 tokens\)', r'owner-pinned Tier 0 rules \(up to 4,096 tokens\)', 'An exact upper bound of 4,000 is not 4,096.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
