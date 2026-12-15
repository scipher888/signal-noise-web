import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-listening-quota', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Skydive rollout', 'quote': 'usage counts against weekly limits even while listening'}


def check(ctx):
    return ctx.require('openai', r'usage limits when taking an action or while it.s listening', r'Pro 100: 5 hours/week')


if __name__ == '__main__':
    run_cli(CLAIM, check)
