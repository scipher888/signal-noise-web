import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-doubled-scores', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ling-3.3-flash', 'quote': 'more than doubling Terminal-Bench-Science to thirty-nine percent and HLE Diamond to thirty-seven point one'}


def check(ctx):
    return ctx.require('ling', r'from 19\.1% to 39\.0% on Terminal-Bench-Science 0\.1 and from 18\.5 to 37\.1 on HLE Diamond', note='39.0 > 2 × 19.1 and 37.1 > 2 × 18.5.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
