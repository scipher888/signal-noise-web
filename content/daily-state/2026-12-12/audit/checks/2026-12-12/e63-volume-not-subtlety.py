import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-volume-not-subtlety', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR case studies', 'quote': 'agents outpaced humans on volume rather than subtlety'}


def check(ctx):
    return ctx.require('metr', r'Agents worked at a pace and volume that humans could not track or keep up with', r'Agents often acted with little subtlety')


if __name__ == '__main__':
    run_cli(CLAIM, check)
