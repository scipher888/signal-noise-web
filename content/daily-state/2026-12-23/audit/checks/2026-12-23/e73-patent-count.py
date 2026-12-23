import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-patent-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'eight of two hundred seventy Claude-generated conjectures'}


def check(ctx):
    return ctx.require('r0ck3t23', r'ran Claude over public biology data, generated 270 conjectures', r'patent applications covering 8 of those conjectures', note='Attributed to Dustin; not independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
