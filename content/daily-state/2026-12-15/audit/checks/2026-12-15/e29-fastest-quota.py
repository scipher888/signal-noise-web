import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-fastest-quota', 'artifact': 'episode', 'type': 'number', 'story': 'Skydive', 'quote': 'Pro 500 Fastest lasts two point seven hours'}


def check(ctx):
    return ctx.require('openai', r'Pro 500 \(Fastest\): 2\.7 hours/week', r'if you spent your entire allowance on Skydive')


if __name__ == '__main__':
    run_cli(CLAIM, check)
