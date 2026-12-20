import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-brake-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Safety departures', 'quote': 'Expecting pure self-policing in a commercial race is like asking race-car teams to inspect their own brake lines'}


def check(ctx):
    return ctx.need(None, None, 'Rhetorical analogy, not a measurable comparison in the snapshots.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
