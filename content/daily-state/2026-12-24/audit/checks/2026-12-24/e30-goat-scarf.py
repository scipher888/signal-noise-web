import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-goat-scarf', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': "cloth catching on a mountain goat's horns"}


def check(ctx):
    return ctx.require('openai', r'Carry a red scarf from a market stall to a mountain goat’s horns', r'the moment it catches on the goat’s horns happens within that same continuous simulation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
