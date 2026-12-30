import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-credential-link', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': 'Exploiting a vulnerability tied to an employee credential'}


def check(ctx):
    return ctx.require('deepmind', r'The attacker exploited a vulnerability involving an employee credential')


if __name__ == '__main__':
    run_cli(CLAIM, check)
