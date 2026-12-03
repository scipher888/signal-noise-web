import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-critical-upgrades', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal statement', 'quote': 'rapid upgrades across critical infrastructure'}


def check(ctx):
    return ctx.require('pqc', r'expeditiously upgrade our digital infrastructure and cybersecurity capabilities', r'critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
