import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-safety-boundary-view', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed AI', 'quote': 'I am genuinely split on the long-run safety boundary'}


def check(ctx):
    return ctx.need(None, None, 'First-person judgment is not independently verifiable.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
