import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-moral-high-ground', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude telemetry', 'quote': 'users hold the moral high ground regardless of how the court rules'}


def check(ctx):
    return ctx.need(None, None, 'Moral judgment independent of legal findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
