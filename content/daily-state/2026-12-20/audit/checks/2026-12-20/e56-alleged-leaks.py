import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-alleged-leaks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Safety departures', 'quote': 'alleged leaks'}


def check(ctx):
    return ctx.require('safety', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information')


if __name__ == '__main__':
    run_cli(CLAIM, check)
