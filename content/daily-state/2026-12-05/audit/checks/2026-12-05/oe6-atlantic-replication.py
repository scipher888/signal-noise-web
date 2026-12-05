import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-atlantic-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Atlantic-CC', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated')
    p = r'\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b[\s\S]{0,220}\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b|\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b[\s\S]{0,180}\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Do not imply that open reproduction code amounts to independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
