import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-agency-assessment', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Post-quantum migration', 'quote': 'agencies assess there is no immediate widespread threat'}


def check(ctx):
    return ctx.require('framing', r'joint press release from ONCD, NSA, and CISA.*explicit assessment of no immediate widespread threat')


if __name__ == '__main__':
    run_cli(CLAIM, check)
