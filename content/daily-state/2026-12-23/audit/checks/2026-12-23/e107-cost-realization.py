import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-cost-realization', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'cutting detector costs in half'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'actual construction costs were cut exactly in half', r'finding an optimum at roughly half the cost of the leading design in the literature', 'The reduction is approximate and based on a design comparison, not realized construction costs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
