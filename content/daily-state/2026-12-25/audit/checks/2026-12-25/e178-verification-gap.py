import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e178-verification-gap', 'artifact': 'episode', 'type': 'opinion', 'story': 'Conclusion', 'quote': "today's debates show the gap between claiming capability and bearing the cost of verification"}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
