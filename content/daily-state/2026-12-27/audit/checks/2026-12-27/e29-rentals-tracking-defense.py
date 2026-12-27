import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-rentals-tracking-defense', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': 'Huang and Copes note recurring rentals, lifecycle tracking, and cheap open cyber defense'}


def check(ctx):
    return ctx.require('nvidia2', r'Renting compute turns one-time hardware sales into what Huang hopes will become one of the largest recurring-revenue businesses', r'Because Nvidia still owns the asset, it can monitor where the hardware is physically and digitally all the way through end-of-life disposal', r'He thinks 99% of defensive cybersecurity work should run on open and practically free models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
