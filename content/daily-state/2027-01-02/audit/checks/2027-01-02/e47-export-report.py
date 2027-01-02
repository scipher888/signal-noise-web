import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-export-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'alekseimai reported today that European data exports returned zero Codex Desktop sessions'}


def check(ctx):
    return ctx.require('closed2', r'alekseimai commented on Jan 2, 2027', r'In our November check of official EU data exports,.*local Codex Desktop sessions weren.t there at all \(0 sessions returned', note='January 2 comment about a November check; not a finding about all EU exports.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
