import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-provisional-not-foldseek', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'filed a provisional patent on FRIDGE, not Foldseek'}


def check(ctx):
    q = ctx.find('steinegger', r'Its filings related to FRIDGE are provisional applications, which secure an early date but aren.t granted patents')
    return ctx.fail('steinegger', q, 'A provisional patent application was filed; a provisional patent was not granted.') if q else ctx.need('steinegger', None, 'Need the filing status and subject.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
