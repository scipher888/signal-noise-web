import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-permission-rounding', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'sixty-one thousand permission checks in a day'}


def check(ctx):
    q = ctx.find('anthropic', r'In one day, the team asked another agent for permission 61,435 times')
    return ctx.fail('anthropic', q, 'The exact figure is 61,435; the claim omits an approximation qualifier.') if q else ctx.need('anthropic', None, 'Verify the daily count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
