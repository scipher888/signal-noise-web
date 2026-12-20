import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-departures', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'twenty-four lab departures'}


def check(ctx):
    return ctx.support_or_contradict('polymarket', r'exactly 24 .*specialists have left', r'At least 24 AI safety .*specialists have left', 'The reported tally is a lower bound, not an exact total.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
