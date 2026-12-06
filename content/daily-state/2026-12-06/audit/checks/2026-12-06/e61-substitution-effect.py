import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-substitution-effect', 'artifact': 'episode', 'type': 'comparison', 'story': 'Chip export controls', 'quote': 'export bans delay China briefly while accelerating domestic substitution'}


def check(ctx):
    q = ctx.find('us', r'export controls and nationalist rhetoric will not produce lasting hegemony')
    return ctx.need('us', q, 'Failure to achieve lasting hegemony does not establish a brief delay or accelerated domestic substitution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
