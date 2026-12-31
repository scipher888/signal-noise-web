import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-november-cutoff', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude access', 'quote': 'SpaceX disabled Claude for SpaceX and Tesla in November'}


def check(ctx):
    return ctx.require('spacex', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too', r'The access was cut in November')


if __name__ == '__main__':
    run_cli(CLAIM, check)
