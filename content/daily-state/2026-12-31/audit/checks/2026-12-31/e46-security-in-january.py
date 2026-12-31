import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-security-in-january', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'is shifting top researchers to security in January'}


def check(ctx):
    return ctx.require('darioamodei', r'we’ve been reallocating some of our best capabilities staff to security over the last few months', r'We plan to increase this prioritization even further in January', note='January is a planned acceleration of an existing shift.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
