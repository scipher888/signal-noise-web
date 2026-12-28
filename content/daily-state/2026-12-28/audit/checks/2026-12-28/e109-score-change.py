import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-score-change', 'artifact': 'episode', 'type': 'comparison', 'story': 'Riemann eight K and Qwen', 'quote': 'from twenty-two point four five percent to forty-six point three eight percent'}


def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to 46\.38%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
