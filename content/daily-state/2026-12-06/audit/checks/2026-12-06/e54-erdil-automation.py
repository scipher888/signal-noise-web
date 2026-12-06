import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-erdil-automation', 'artifact': 'episode', 'type': 'number', 'story': 'AI timelines', 'quote': 'full automation to take fifteen to twenty years'}


def check(ctx):
    return ctx.require('framing', r'Erdil.*full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years', note='The framing does not state a time to full automation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
