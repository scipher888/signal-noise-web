import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-single-card-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Four dollars and seventy-one cents on one consumer graphics card'}


def check(ctx):
    return ctx.require('pocketrl', r'on a single RTX 5090 for just \$4\.71\b', note='This is the reported cost of the run, not of buying the card.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
