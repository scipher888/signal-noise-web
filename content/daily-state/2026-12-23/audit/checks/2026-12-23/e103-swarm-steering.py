import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-swarm-steering', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'human steering drops under three percent inside sprawling agent swarms'}


def check(ctx):
    return ctx.require('metr', r'according to a classifier that Anthropic uses to identify “steers”', r'around 15% of steers came from humans over the chat interface', r'By late October, these shares were less than 3% and more than 45%', note='The denominator is classified steers, not all agent actions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
