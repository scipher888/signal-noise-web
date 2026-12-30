import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-dean-likes', 'artifact': 'episode', 'type': 'number', 'story': 'Discovery Loop', 'quote': 'over forty-three hundred likes on X'}


def check(ctx):
    q = ctx.find('jeffdean', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('jeffdean', q, 'No exact snapshot like count.')
    return ctx.ok('jeffdean', q) if int(m[1].replace(',', '')) > 4300 else ctx.fail('jeffdean', q, 'Count does not exceed 4,300.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
