import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition', 'quote': 'Saturday, December 26th'}


def check(ctx):
    q = ctx.find('opus', r'Published December 26, 2026')
    return ctx.ok('opus', q, 'Using the edition year 2026, December 26 is Saturday.') if q and (26 + 30 + 26 + 6 + 5) % 7 == 0 else ctx.need('opus', q, 'Verify the sign-off date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
