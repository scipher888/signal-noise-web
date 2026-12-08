import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-reported-bottlenecks', 'artifact': 'episode', 'type': 'attribution', 'story': 'MIT–Anthropic trial', 'quote': 'researchers called finding data and writing prose their main bottlenecks, not coding'}


def check(ctx):
    return ctx.require('anthropic', r'Participants reported that data availability and writing, rather than coding and data management, were the key barriers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
