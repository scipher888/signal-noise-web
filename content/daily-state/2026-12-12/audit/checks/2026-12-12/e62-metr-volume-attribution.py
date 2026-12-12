import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-metr-volume-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR case studies', 'quote': 'METR found agents outpaced humans on volume rather than subtlety'}


def check(ctx):
    return ctx.require('metr', r'Agents worked at a pace and volume that humans could not track or keep up with, which differentially favored agents in many adversarial settings', r'Agents often acted with little subtlety and made basic mistakes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
