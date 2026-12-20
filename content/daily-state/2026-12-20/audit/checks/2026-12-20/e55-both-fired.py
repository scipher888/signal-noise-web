import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-both-fired', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'firing both over alleged leaks'}


def check(ctx):
    return ctx.require('safety', r'Balesni and Korbak were both fired', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information')


if __name__ == '__main__':
    run_cli(CLAIM, check)
