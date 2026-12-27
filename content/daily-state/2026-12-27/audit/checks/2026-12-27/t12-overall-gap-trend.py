import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-overall-gap-trend', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Open-model frontier gap', 'quote': 'the overall frontier gap widening from 6.3 to 16.2 months'}


def check(ctx):
    return ctx.require('open', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026.*trend in ECI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
