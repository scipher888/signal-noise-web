import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-release-stands-out', 'artifact': 'episode', 'type': 'opinion', 'story': 'Hono release', 'quote': "today's web framework news stands out"}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
