import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-reactions-overreach', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'cautioning that some reactions overreach'}


def check(ctx):
    return ctx.require('swyx', r'for the record i think some of this is overreacting')


if __name__ == '__main__':
    run_cli(CLAIM, check)
