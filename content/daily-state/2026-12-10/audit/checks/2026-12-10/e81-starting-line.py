import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-starting-line', 'artifact': 'episode', 'type': 'opinion', 'story': 'Independent audits', 'quote': 'per-query medians are only the starting line'}


def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of evidentiary sufficiency.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
