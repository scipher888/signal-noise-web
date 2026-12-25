import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-amy-likes', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': 'over thirteen hundred likes'}


def check(ctx):
    q = ctx.find('amy787', r'\b(?:1,?3\d{2}|1,?[4-9]\d{2}|[2-9],?\d{3}) likes\b')
    if not q:
        return ctx.need('amy787', None, 'No verifiable engagement count.')
    m = re.search(r'([\d,]+) likes', q, re.I)
    return ctx.ok('amy787', q) if int(m[1].replace(',', '')) > 1300 else ctx.fail('amy787', q, 'Exactly 1,300 is not over 1,300.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
