import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-taping-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'taped Wednesday, December 9th'}


def check(ctx):
    return ctx.require('framing', r'tap(?:ed|ing).*Wednesday, December 9(?:th)?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
