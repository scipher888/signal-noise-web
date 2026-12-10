import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-detail-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Report scope', 'quote': 'unusually detailed'}


def check(ctx):
    return ctx.need(None, None, 'No objective benchmark for unusual detail.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
