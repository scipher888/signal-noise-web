import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-customer-retention', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closing commentary', 'quote': 'commercial boundaries, client privacy, and unit economics decide who keeps customers'}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis and causal generalization, not a measured retention result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
