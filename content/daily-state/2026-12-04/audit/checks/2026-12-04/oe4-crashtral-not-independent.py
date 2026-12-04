import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-crashtral-not-independent', 'artifact': 'episode', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|validated|verified)|no independent (?:replication|validation|verification)|not independent replication|independent (?:replication|validation|verification) (?:is still needed|has yet to happen)') else ctx.fail('framing', q, 'Distinguish Crashtral preview and partner evaluations from independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
