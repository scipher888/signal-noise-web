import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-likes', 'artifact': 'episode', 'type': 'number', 'story': 'DeClaude backlash', 'quote': 'over eighteen thousand likes'}


def check(ctx):
    q = ctx.find('joshmanders', r'\b[\d,]+ likes\b')
    if q:
        m = re.search(r'([\d,]+) likes', q, re.I)
        if m:
            return ctx.ok('joshmanders', q) if int(m[1].replace(',', '')) > 18000 else ctx.fail('joshmanders', q, 'Count is not above 18,000.')
    return ctx.require('joshmanders', r'(?:over|more than) 18,?000 likes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
