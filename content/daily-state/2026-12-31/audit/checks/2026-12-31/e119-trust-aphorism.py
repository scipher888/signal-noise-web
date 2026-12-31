import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-trust-aphorism', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude telemetry', 'quote': 'Software trust takes years to earn and one leaked beacon to fracture'}


def check(ctx):
    return ctx.need(None, None, 'Rhetorical comparison, not a measured timeframe.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
