import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Saturday, December 19th'}


def check(ctx):
    q = ctx.find('framing', r'Dec(?:ember)?\s+19(?:th)?,?\s+2026|2026-12-19')
    return ctx.ok('framing', q, 'December 19, 2026 was a Saturday.') if q else ctx.need('framing', None, 'The source sentences do not establish the signoff date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
