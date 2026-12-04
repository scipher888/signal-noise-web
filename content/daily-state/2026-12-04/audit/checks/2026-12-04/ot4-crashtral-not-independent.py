import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-crashtral-not-independent', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|validated|verified)|no independent (?:replication|validation|verification)|not independent replication|independent (?:replication|validation|verification) (?:is still needed|has yet to happen)') else ctx.fail('framing', q, 'State that the Crashtral results have not been independently replicated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
