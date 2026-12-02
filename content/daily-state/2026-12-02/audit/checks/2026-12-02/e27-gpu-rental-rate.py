import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-gpu-rental-rate', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'GPU rentals run roughly thirty cents an hour'}


def check(ctx):
    q = ctx.find('singularityhack', r'@Marcinald.*you can rent for 30 cents per hour')
    if q:
        return ctx.fail('singularityhack', q, 'A reply saying a card can be rented at that rate is narrower than a claim about typical GPU rental prices.')
    return ctx.need('singularityhack', None, 'No representative rental-price evidence found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
