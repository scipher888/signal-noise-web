import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-surface-tidiness', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini commentary', 'quote': "today's debates expose the danger of confusing surface tidiness with real control"}


def check(ctx):
    return ctx.need(None, None, 'This is an editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
