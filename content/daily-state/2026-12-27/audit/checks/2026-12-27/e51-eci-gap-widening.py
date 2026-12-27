import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-eci-gap-widening', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'the overall gap widening from six point three to sixteen point two months'}


def check(ctx):
    return ctx.require('open', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026.*trend in ECI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
