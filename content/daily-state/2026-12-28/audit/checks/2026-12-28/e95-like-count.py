import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-like-count', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'over twenty-four hundred likes'}


def check(ctx):
    q = ctx.find('pshs04', r'\b(?:2,4\d\d|24\d\d|2,[5-9]\d\d|[3-9],\d{3})\s+likes\b')
    if q and int(re.search(r'[\d,]+(?=\s+likes)', q, re.I).group().replace(',', '')) > 2400:
        return ctx.ok('pshs04', q)
    return ctx.need('pshs04', q, 'The supplied post snapshot does not show a verifiable like count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
