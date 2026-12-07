import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-state-legislation-record', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': "defending his work shaping California's S B 1047, backing S B 53, and advancing bills in six states"}


def check(ctx):
    return ctx.require('darioamodei', r'I’ll start with SB 1047', r'I ended up personally writing down several possible alternative architectures for the bill', r'We were very clear that SB 53 was a start', r'advance bills that were stronger than SB 53 in FL, TN, UT, LA, and MA', r'In IL I believe we were instrumental in enacting the strongest law in the nation', note='Five states are named for advancing bills, and Illinois separately for claimed help enacting a law.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
