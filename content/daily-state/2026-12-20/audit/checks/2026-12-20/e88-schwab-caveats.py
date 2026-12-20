import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-schwab-caveats', 'artifact': 'episode', 'type': 'attribution', 'story': 'API costs and quotas', 'quote': 'Schwab notes Vals Index ranks Claude higher, rival pricing may be subsidized, and benchmarks remain imperfect'}


def check(ctx):
    q = ctx.find('claude', r'Index ranks Claude more competitively')
    if q:
        return ctx.fail('claude', q, 'More competitive does not specify a higher ordinal rank; the other two caveats do not establish that stronger claim.')
    return ctx.need('claude', None, 'Need the ranking and the other two author caveats.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
