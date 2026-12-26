import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition', 'quote': 'Saturday, December 26th, 2026'}


def check(ctx):
    q = ctx.find('opus', r'Published December 26, 2026')
    return ctx.ok('opus', q, 'December 26, 2026 falls on Saturday.') if q and (26 + 30 + 26 + 6 + 5) % 7 == 0 else ctx.need('opus', q, 'Check the edition date and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
