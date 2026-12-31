import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-times-cutoff', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude access', 'quote': 'A New York Times report covered by Electrek says SpaceX disabled Claude for SpaceX and Tesla'}


def check(ctx):
    return ctx.require('spacex', r'according to a new report from The New York Times', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too', r'Tesla lost Claude AI for days after SpaceX used it to train Grok: report \| Electrek')


if __name__ == '__main__':
    run_cli(CLAIM, check)
