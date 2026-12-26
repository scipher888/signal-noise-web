import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-open-weight-history', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ling-3.3-flash', 'quote': 'History in open weights rewards teams whose models survive messy, unmodified third-party evaluations, not viral victory laps'}


def check(ctx):
    return ctx.need(None, None, 'Broad historical and editorial generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
