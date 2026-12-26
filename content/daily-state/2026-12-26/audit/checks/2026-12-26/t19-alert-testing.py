import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-alert-testing', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'Detection and Response alerts largely untested'}


def check(ctx):
    return ctx.require('metr2', r'due to time and access constraints, our conclusions about D&R.s relevant alerts are limited', r'We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
