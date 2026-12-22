import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-claude-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic Claude', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark tables, pricing, and safeguard disclosures; not independent replication')
    p = r'(?:Anthropic|FrontierCode|57\.6%).{0,180}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Anthropic|FrontierCode)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the independent-replication caveat for Anthropic’s reported results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
