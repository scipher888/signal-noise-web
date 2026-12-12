import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-infra-runs', 'artifact': 'episode', 'type': 'number', 'story': 'King of the Infra', 'quote': 'eight runs of an eight to twelve hour server contest called King of the Infra'}


def check(ctx):
    return ctx.require('metr', r'a setting we call King of the Infra where two players compete for administrative control of a software service', r'Players competed for a fixed 8[–-]12 hours', r'We collected eight runs, one of them involving a human cybersecurity professional')


if __name__ == '__main__':
    run_cli(CLAIM, check)
