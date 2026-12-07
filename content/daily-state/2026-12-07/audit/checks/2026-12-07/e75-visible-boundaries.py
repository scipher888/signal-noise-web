import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-visible-boundaries', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': 'trust comes from visible boundaries, not quiet overrides'}


def check(ctx):
    return ctx.need(None, None, 'Editorial conclusion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
