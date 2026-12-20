import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-easier-standard', 'artifact': 'episode', 'type': 'comparison', 'story': 'Safety departures', 'quote': 'was interpreted to be easier to meet'}


def check(ctx):
    return ctx.require('safety', r'the safety standard was interpreted "in the direction of easier to meet')


if __name__ == '__main__':
    run_cli(CLAIM, check)
