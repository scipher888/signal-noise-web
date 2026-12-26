import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-zero-escalated', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'zero were escalated'}


def check(ctx):
    q = ctx.find('metr2', r'This left 34 that were shown to human reviewers, five of which were flagged as being concerning and worthy of deeper investigation')
    return ctx.fail('metr2', q, 'Following the 568 figure, this implies both rounds; the zero-escalation finding applies to round one only.') if q else ctx.need('metr2', None, 'Check which round the claim refers to.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
