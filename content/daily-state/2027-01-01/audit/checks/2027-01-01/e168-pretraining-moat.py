import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e168-pretraining-moat', 'artifact': 'episode', 'type': 'opinion', 'story': 'River one', 'quote': 'raw pretraining scale stops functioning as an unassailable moat'}


def check(ctx):
    return ctx.need(None, None, 'Competitive interpretation, not established by a single run.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
