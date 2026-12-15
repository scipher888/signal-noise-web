import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-listening-quota', 'artifact': 'episode', 'type': 'number', 'story': 'Skydive', 'quote': 'Burning an entire weekly allowance in a few hours of active listening'}


def check(ctx):
    return ctx.require('openai', r'usage limits when taking an action or while it.s listening.*if you spent your entire allowance on Skydive', r'Pro 500 \(Fastest\): 2\.7 hours/week', r'Pro 100: 5 hours/week', note='Applies to specified tiers, not every weekly allowance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
