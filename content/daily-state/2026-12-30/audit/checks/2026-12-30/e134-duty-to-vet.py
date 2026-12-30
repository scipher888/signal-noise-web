import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-duty-to-vet', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude constitution', 'quote': 'Inviting religious thinkers carries an obvious duty to vet public wartime statements before seating them beside founders'}


def check(ctx):
    return ctx.need(None, None, 'Normative duty, not a claim resolvable by text matching.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
