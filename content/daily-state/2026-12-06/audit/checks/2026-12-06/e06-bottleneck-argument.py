import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-bottleneck-argument', 'artifact': 'episode', 'type': 'opinion', 'story': 'Overview', 'quote': "Across today's reporting and podcasts, the real argument is between bottleneck optimism and systems reality."}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
