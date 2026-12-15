import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-commentator-optimism', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': "Optimists like @kimmonismus celebrate OpenAI's view that AI-expanded comprehension can encompass curing cancer, reversing biological aging, material abundance, and galaxy exploration under human direction"}


def check(ctx):
    return ctx.require('kimmonismus', r'Curing cancer', r'Reversing biological aging', r'Universal material abundance', r'Exploring the far reaches of our galaxy', r'they think we can actually understand the science behind it all', r'you have no idea how excited I am', r'under human direction', note='The comment supports excitement about comprehension; verify the added human-direction qualifier in this attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
