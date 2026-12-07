import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-six-states', 'artifact': 'episode', 'type': 'number', 'story': 'Frontier AI regulation', 'quote': 'advancing bills in six states'}


def check(ctx):
    q = ctx.find('darioamodei', r'advance bills that were stronger than SB 53 in FL, TN, UT, LA, and MA')
    i = ctx.find('darioamodei', r'In IL I believe we were instrumental in enacting')
    if q and i:
        return ctx.ok('darioamodei', q, 'Five states listed here plus Illinois in the next sentence, where Amodei claims help enacting a law.')
    return ctx.need('darioamodei', q, 'Verify the five-plus-one count and the different legislative outcomes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
