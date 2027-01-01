import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e172-open-competition', 'artifact': 'episode', 'type': 'opinion', 'story': 'River one', 'quote': 'cheaper open weights push competition away from secret checkpoints and toward execution and user trust'}


def check(ctx):
    return ctx.need(None, None, 'Market interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
