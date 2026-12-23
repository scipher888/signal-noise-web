import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-adversarial-harnesses', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'until constrained by heavy adversarial test harnesses'}


def check(ctx):
    return ctx.require('anthropic', r'multiple layers of adversarial review.*implementing tests and benchmarks', r'It took several rounds of attack and repair before the reviewer signed off')


if __name__ == '__main__':
    run_cli(CLAIM, check)
