import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-early-tester', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'early tester Dan Shipper of Every'}


def check(ctx):
    return ctx.require('danshipper', r'We.ve had early access at @every for a couple of weeks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
