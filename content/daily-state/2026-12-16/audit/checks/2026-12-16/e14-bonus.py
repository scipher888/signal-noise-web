import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-bonus', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'fifteen-thousand-dollar signing bonuses'}


def check(ctx):
    q = ctx.find('russia', r'one-time bonus of \$15,000.{1,3}paid upon arrival in Russia')
    return ctx.fail('russia', q, 'The specific $15,000 offer was a promised arrival payment, not a payment upon signing.') if q else ctx.need('russia', None, 'Check when the promised bonus was due.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
