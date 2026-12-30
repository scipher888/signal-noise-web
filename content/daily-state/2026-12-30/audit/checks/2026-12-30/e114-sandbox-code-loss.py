import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-sandbox-code-loss', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'still loses code from a testing sandbox through an employee credential flaw'}


def check(ctx):
    return ctx.require('deepmind', r'cyber intrusion into a standalone cloud testing environment', r'exploited a vulnerability involving an employee credential to obtain copies of code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
