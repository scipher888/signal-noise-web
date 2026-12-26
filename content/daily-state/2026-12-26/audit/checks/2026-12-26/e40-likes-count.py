import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-likes-count', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'over thirteen hundred likes'}


def check(ctx):
    q = ctx.find('0x0sojalsec', r'\b[\d,]+\s+likes\b')
    if not q:
        return ctx.need('0x0sojalsec', None, 'No exact likes count in the snapshot.')
    n = int(re.search(r'([\d,]+)\s+likes\b', q, re.I)[1].replace(',', ''))
    return ctx.ok('0x0sojalsec', q) if n > 1300 else ctx.fail('0x0sojalsec', q, 'The count does not exceed 1,300.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
