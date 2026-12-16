import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-offices', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'across five offices'}


def check(ctx):
    q = ctx.find('russia', r'at least 52 people, around 30 of whom were salaried employees based in five offices in Moscow')
    return ctx.fail('russia', q, 'The five-office qualifier applies to around 30 salaried employees, not all 52 or more staff.') if q else ctx.need('russia', None, 'Check which staff worked in the five offices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
