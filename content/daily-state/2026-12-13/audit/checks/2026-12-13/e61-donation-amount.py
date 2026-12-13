import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-donation-amount', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'forty-five thousand seven hundred fifty dollars'}


def check(ctx):
    q = ctx.find('impidev', r'gave their principal campaign committees at least \$45,750')
    if q:
        return ctx.fail('impidev', q, 'The reported amount is a lower bound, not an exact total.')
    return ctx.need('impidev', None, 'Need the quantified donation tally.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
