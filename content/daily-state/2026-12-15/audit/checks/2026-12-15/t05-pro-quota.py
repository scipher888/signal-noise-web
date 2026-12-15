import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-pro-quota', 'artifact': 'takeaways', 'type': 'number', 'story': 'Skydive rollout', 'quote': 'burning a Pro 100 quota in five hours'}


def check(ctx):
    return ctx.require('openai', r'if you spent your entire allowance on Skydive', r'Pro 100: 5 hours/week')


if __name__ == '__main__':
    run_cli(CLAIM, check)
