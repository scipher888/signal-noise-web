import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-paid-adoption', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'thirty-one percent paid out of pocket versus fourteen percent of controls'}


def check(ctx):
    return ctx.require('anthropic', r'After their free months ended, 31% paid for Claude Max, compared with 14% of the control group')


if __name__ == '__main__':
    run_cli(CLAIM, check)
