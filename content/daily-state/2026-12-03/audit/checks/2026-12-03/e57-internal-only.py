import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-internal-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Capability debate', 'quote': 'internal-only models'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'\(internal-only\) models which have apparently')


if __name__ == '__main__':
    run_cli(CLAIM, check)
