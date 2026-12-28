import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-debates', 'artifact': 'episode', 'type': 'number', 'story': 'Episode framing', 'quote': 'four debates'}


def check(ctx):
    return ctx.require('framing', r'STORY: Anthropic Disables Hidden', r'STORY: Google DeepMind Adds Cryptanalysis', r'STORY: Anthropic Engineer.s Deleted Posts', r'STORY: Riemann-8K Mines', note='The scan lists four stories; this checks the count, not whether each constitutes a debate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
