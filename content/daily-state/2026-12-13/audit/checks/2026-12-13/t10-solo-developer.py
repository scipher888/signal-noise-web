import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-solo-developer', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Offline Ergo demo', 'quote': 'Solo Wisconsin developer Ken Rheingans'}


def check(ctx):
    return ctx.require('open', r'I.m Ken Rheingans, the solo developer and creator of the offline AI products', r'Built in Wisconsin')


if __name__ == '__main__':
    run_cli(CLAIM, check)
