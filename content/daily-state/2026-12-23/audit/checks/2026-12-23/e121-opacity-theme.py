import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-opacity-theme', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': "today's debates revolve around verification under opacity"}


def check(ctx):
    return ctx.need(None, None, 'Editorial theme.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
