import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-location-permission', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': 'mobile apps could share location if allowed'}


def check(ctx):
    return ctx.require('closed', r'Claude.s mobile app may have shared location information with Sift.*if given location access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
