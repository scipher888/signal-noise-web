import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-assessment-and-upgrades', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal statement', 'quote': 'CISA, the NSA, and the White House cyber office stressed there is no immediate and widespread threat, yet called for rapid upgrades across critical infrastructure'}


def check(ctx):
    if ctx.absent('framing', r'joint press release from ONCD, NSA, and CISA'):
        return ctx.need('framing', None, 'Joint attribution not established.')
    return ctx.require('pqc', r'Our current assessment.*do not present an immediate and widespread threat to that cryptography', r'expeditiously upgrade our digital infrastructure and cybersecurity capabilities', r'critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
