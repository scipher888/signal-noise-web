import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-benchmark-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'AI self-replication', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:benchmark|lab test|self[- ]replication test|Palisade.{0,100}results?).{0,220}\b(?:not independently (?:replicated|verified)|no independent replication)\b|\b(?:no independent replication|not independently replicated)\b.{0,120}(?:benchmark|lab test)'):
        return ctx.fail('framing', q, 'The numeric lab results need an independent-replication caveat; the takeaway does not recount the Perplexity incident itself.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
