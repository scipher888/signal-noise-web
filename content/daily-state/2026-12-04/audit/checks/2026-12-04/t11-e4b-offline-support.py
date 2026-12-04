import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-e4b-offline-support', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'offline E4B support'}


def check(ctx):
    return ctx.require('medgemma', r'MedGemma 2 E4B is built for mobile devices and offline workstations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
