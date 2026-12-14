import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-on-air-timing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'As 60 Minutes noted on air, Anthropic published its Model 7 risk updates twenty-four hours after that taping'}


def check(ctx):
    return ctx.require('framing', r'60 Minutes.*noted on air.*(?:24|twenty-four) hours after.*tap')


if __name__ == '__main__':
    run_cli(CLAIM, check)
