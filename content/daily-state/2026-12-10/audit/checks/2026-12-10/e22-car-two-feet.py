import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-car-two-feet', 'artifact': 'episode', 'type': 'comparison', 'story': 'Median emissions', 'quote': 'roughly what a gas car emits driving two feet'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.15 grams of CO₂ equivalent, about what a gas-powered car emits driving two feet')


if __name__ == '__main__':
    run_cli(CLAIM, check)
