import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e161-open-api', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'until open API access arrives'}


def check(ctx):
    return ctx.require('spacexsi', r'Apply to join the Grok 5 beta', note='Supports current gating, not a date or promise of unrestricted access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
