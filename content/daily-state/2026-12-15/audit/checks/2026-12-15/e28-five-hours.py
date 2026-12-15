import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-five-hours', 'artifact': 'episode', 'type': 'number', 'story': 'Skydive', 'quote': 'weekly Pro 100 or Business Premium limits buy five hours'}


def check(ctx):
    return ctx.require('openai', r'Pro 100: 5 hours/week', r'Business Premium: 5 hours/week', r'if you spent your entire allowance on Skydive')


if __name__ == '__main__':
    run_cli(CLAIM, check)
