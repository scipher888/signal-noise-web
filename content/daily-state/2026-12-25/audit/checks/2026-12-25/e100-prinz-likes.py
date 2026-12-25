import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-prinz-likes', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'over twelve hundred likes'}


def check(ctx):
    q = ctx.find('deredleritt3r', r'\b[\d,]+ likes\b')
    if not q:
        return ctx.need('deredleritt3r', None, 'No visible like count.')
    n = int(re.search(r'([\d,]+) likes', q, re.I)[1].replace(',', ''))
    return ctx.ok('deredleritt3r', q) if n > 1200 else ctx.fail('deredleritt3r', q, 'The count does not exceed 1,200.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
