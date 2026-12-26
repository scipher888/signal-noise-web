import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-limited-alert-testing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'left Detection and Response alerts largely untested'}


def check(ctx):
    return ctx.require('metr2', r'We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
