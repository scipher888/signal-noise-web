import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-sottiaux-june', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Thibault Sottiaux confirmed a June bug'}


def check(ctx):
    return ctx.require('spacexsi2', r'@thsottiaux confirmed a real bug introduced in June', note='Secondary reporting of the confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
