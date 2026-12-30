import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-rashid-likes', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'over thirty-four hundred likes'}


def check(ctx):
    q = ctx.find('wallyrashid', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('wallyrashid', q, 'No exact snapshot like count.')
    return ctx.ok('wallyrashid', q) if int(m[1].replace(',', '')) > 3400 else ctx.fail('wallyrashid', q, 'Count does not exceed 3,400.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
