import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-reaction', 'artifact': 'episode', 'type': 'qualifier', 'story': 'NemoChonks', 'quote': 'sparking excitement over efficiency alongside friction over licensing'}


def check(ctx):
    return ctx.require('natolambert', r'These models look very impressive', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses', note='One documented reaction; human review is needed to rate the breadth and the specific efficiency rationale.') if ctx.find('sadalbert10', r'Wait until people realize what 63 GB \(95B / 7B active\) in native MXFP4 actually means') else ctx.need('sadalbert10', None, 'Need an efficiency-focused reaction as well as license criticism.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
