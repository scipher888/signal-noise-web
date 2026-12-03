import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-migration-agencies', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Post-quantum migration', 'quote': 'CISA, the NSA, and the White House cyber office urged faster migration to post-quantum cryptography'}


def check(ctx):
    if ctx.absent('framing', r'joint press release from ONCD, NSA, and CISA'):
        return ctx.need('framing', None, 'Joint agency attribution not found.')
    return ctx.require('pqc', r'to accelerate the nation.s transition to a post-quantum cryptography readiness posture', r'the Administration has further accelerated this effort', r'expeditiously upgrade our digital infrastructure')


if __name__ == '__main__':
    run_cli(CLAIM, check)
