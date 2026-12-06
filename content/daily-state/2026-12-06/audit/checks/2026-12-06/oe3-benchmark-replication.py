import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-benchmark-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent security', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:benchmark|lab test|self[- ]replication test|Palisade.{0,100}results?).{0,220}\b(?:not independently (?:replicated|verified)|no independent replication)\b|\b(?:no independent replication|not independently replicated)\b.{0,120}(?:benchmark|lab test)'):
        return ctx.fail('framing', q, 'A lab-test label is not the same as a caveat that the results lack independent replication here.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
