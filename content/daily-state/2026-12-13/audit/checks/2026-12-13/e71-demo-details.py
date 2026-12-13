import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-demo-details', 'artifact': 'episode', 'type': 'attribution', 'story': 'Offline Ergo', 'quote': "On December 10th, Wisconsin developer Ken Rheingans showed Amazon's Ergo model, with one point one trillion parameters and a six hundred twenty-two gigabyte footprint, running completely offline on a Costco laptop bought on sale for four hundred ninety-nine dollars with sixteen gigabytes of memory"}


def check(ctx):
    return ctx.require('open', r'Ken Rheingans · December 10, 2026', r'I.m Ken Rheingans, the solo developer', r'Built in Wisconsin', r'bought it new on sale at Costco for \$499.*an\s+Acer Aspire Go 15 with 16 GB of memory', r'Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it', note='December 10 is the brief’s publication date, not necessarily the run date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
