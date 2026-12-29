import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-recent-hub-focus', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia model hub', 'quote': 'recent updates focused on specialized tools like Dory two point zero four-billion and C RADIO version five alongside Nemotron three point five, Cosmos three, and Alpamayo two'}


def check(ctx):
    q = ctx.find('nvidia', r'NVIDIA-Nemotron-Labs-Dory2\.0-4B-BF16')
    return ctx.need('nvidia', q, 'Listings establish presence, but not a common update window or whether these releases were the focus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
