import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-no-leaks-needed', 'artifact': 'episode', 'type': 'opinion', 'story': 'Riemann eight K and Qwen', 'quote': 'You do not need leaked breakthroughs when formal verification lets open teams compound their own math skills reliably'}


def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'After fine-tuning on Riemann-8K'), 'One reported result does not establish the broader reliability claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
