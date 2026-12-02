import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-run-time-card-and-cost', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'finish post-training on one RTX 5090 in under eight hours for four dollars and seventy-one cents in rented compute'}


def check(ctx):
    q = ctx.find('pocketrl', r'train a competitive 7B model in less than 8 hours on a single RTX 5090 for just \$4\.71\b')
    r = ctx.find('pocketrl', r'\brent\w*\b.*\$4\.71|\$4\.71.*\brent\w*\b')
    if q and r and ctx.find('pocketrl', r'common to post-train large language models with reinforcement learning with verifiable rewards'):
        return ctx.ok('pocketrl', q, 'The abstract gives the run figures; the rental statement corroborates the cost basis.')
    return ctx.need('pocketrl', q, 'The abstract gives time, card count, and cost, but does not identify the charge as rented compute.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
