import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-request-beta-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': 'SpaceX Super Intelligence launched Grok five in request-only early beta'}


def check(ctx):
    return ctx.require('spacexsi2', r'SpaceXSI announced Grok 5 in request-only early beta')


if __name__ == '__main__':
    run_cli(CLAIM, check)
