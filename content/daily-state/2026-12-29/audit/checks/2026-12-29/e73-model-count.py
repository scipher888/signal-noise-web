import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-model-count', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia model hub', 'quote': 'over one thousand one hundred models'}


def check(ctx):
    q = ctx.find('nvidia', r'\bmodels [\d,]+\b')
    if q:
        m = re.search(r'\bmodels ([\d,]+)\b', q, re.I)
        if m:
            return ctx.ok('nvidia', q) if int(m[1].replace(',', '')) > 1100 else ctx.fail('nvidia', q, 'The model count is not above 1,100.')
    return ctx.need('nvidia', q, 'Need the models listing count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
