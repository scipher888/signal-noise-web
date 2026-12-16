import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-recruitment-tools', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'the actors built a tracking database, multilingual scripts, multi-hop transit routes, crypto payroll sheets, and a sideloaded Android app called OneClickVisa'}


def check(ctx):
    return ctx.require('russia', r'customer relationship management \(CRM\) system designed to track the recruitment pipeline', r'draft scripts in three languages', r'Handlers traveled with recruits on .*multi.*hop.* routes', r'creating payroll sheets for the employees \(who were paid in cryptocurrency', r'used Claude to develop and maintain the OneClickVisa app', r'download an Android application called OneClickVisa', r'install the OneClickVisa app from outside the Google Play Store')


if __name__ == '__main__':
    run_cli(CLAIM, check)
