import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-least-susceptible', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Tracebit video game test', 'quote': 'GPT-6 Astra was the least susceptible'}


def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction')


if __name__ == '__main__':
    run_cli(CLAIM, check)
