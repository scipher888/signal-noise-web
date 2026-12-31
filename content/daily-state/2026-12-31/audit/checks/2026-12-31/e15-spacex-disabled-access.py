import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-spacex-disabled-access', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'SpaceX disabled Claude for SpaceX and Tesla'}


def check(ctx):
    return ctx.require('spacex', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too')


if __name__ == '__main__':
    run_cli(CLAIM, check)
