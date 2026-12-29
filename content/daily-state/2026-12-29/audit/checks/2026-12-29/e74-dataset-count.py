import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-dataset-count', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia model hub', 'quote': 'nearly four hundred datasets'}


def check(ctx):
    q = ctx.find('nvidia', r'\bdatasets [\d,]+\b')
    if q:
        m = re.search(r'\bdatasets ([\d,]+)\b', q, re.I)
        if m:
            n = int(m[1].replace(',', ''))
            if 390 <= n < 400:
                return ctx.ok('nvidia', q, 'Within ten below 400.')
            if n >= 400:
                return ctx.fail('nvidia', q, 'Nearly 400 implies fewer than 400 here.')
    return ctx.need('nvidia', q, 'Review whether the count supports the approximation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
