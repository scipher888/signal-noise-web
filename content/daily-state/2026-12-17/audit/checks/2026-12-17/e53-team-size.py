import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-team-size', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'cite tiny safety teams at Meta and xAI'}


def check(ctx):
    return ctx.require('dummerspast39', r'Meta has .*working primarily on alignment and safety training', r'3 people working on safety', r'When he left xAI had', note='Small-team characterization rests on the X summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
