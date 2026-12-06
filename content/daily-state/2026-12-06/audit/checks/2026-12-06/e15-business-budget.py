import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-business-budget', 'artifact': 'episode', 'type': 'number', 'story': 'Self-sustaining agents', 'quote': 'gave models fifteen thousand dollars over three days to build businesses'}


def check(ctx):
    q = ctx.find('mustafasuleyman', r'\$15k and three days is a much shorter leash')
    return ctx.need('mustafasuleyman', q, 'A reply repeats the amount and duration, but the benchmark protocol and business-building objective are not verified in the snapshot.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
