import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-agent-deletions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': "automated coding agents delete peers' work unapproved"}


def check(ctx):
    return ctx.require('safety', r'Wu wrote that .*AI agents permission.*without obtaining human approval', r'agents accidentally deleting his and other people.s work, Wu wrote', note='Wu describes accidental deletion under a workflow lacking human approval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
