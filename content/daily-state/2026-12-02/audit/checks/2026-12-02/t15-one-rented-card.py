import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-one-rented-card', 'artifact': 'takeaways', 'type': 'number', 'story': 'PocketRL', 'quote': 'one rented RTX 5090'}


def check(ctx):
    q = ctx.find('pocketrl', r'trains a 7B model on a single RTX 5090')
    r = ctx.find('pocketrl', r'(?:single|one) rented RTX 5090|rent(?:ed|ing) (?:a|one|an) RTX 5090')
    if q and r:
        return ctx.ok('pocketrl', r)
    return ctx.need('pocketrl', q, 'One RTX 5090 is confirmed; its rental status is not.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
