import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-quota-verdict', 'artifact': 'episode', 'type': 'opinion', 'story': 'Skydive', 'quote': "today's quota math stings"}


def check(ctx):
    return ctx.need(None, None, 'Subjective assessment of the quota.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
