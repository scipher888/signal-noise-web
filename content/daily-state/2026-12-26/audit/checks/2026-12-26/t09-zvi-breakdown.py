import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-zvi-breakdown', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR control report', 'quote': "Zvi Mowshowitz's breakdown of METR's Anthropic control report"}


def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz')


if __name__ == '__main__':
    run_cli(CLAIM, check)
