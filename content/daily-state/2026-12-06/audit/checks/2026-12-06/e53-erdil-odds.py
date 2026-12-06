import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-erdil-odds', 'artifact': 'episode', 'type': 'number', 'story': 'AI timelines', 'quote': 'ten to twenty percent'}


def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:software singularity|rapid takeoff).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)', note='The framing gives no numeric estimate for Erdil.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
