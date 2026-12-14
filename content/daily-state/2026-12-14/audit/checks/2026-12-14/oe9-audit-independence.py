import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-audit-independence', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math synthesis', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'author-supervised cross-model audit rather than independent human replication')
    a = ctx.art_has(r'author.supervised (?:AI checks|cross.model audit|model checks|reassessment)')
    b = ctx.art_has(r'(?:rather than|not|no|without) independent human (?:replication|verification|review)')
    return ctx.ok('framing', q) if a and b else ctx.fail('framing', q, 'Distinguish author-supervised model checks from independent human replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
