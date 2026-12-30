import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-hard-bans', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'keeps strict bans on mass-casualty weapons and critical infrastructure attacks'}


def check(ctx):
    return ctx.require('claude', r'Claude should never engage in or assist with an attempt to', r'Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties', r'Attack critical infrastructure', r'They are absolute', note='Verifies the current hard constraints; historical continuity requires the earlier version.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
