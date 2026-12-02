import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-pocketrl-no-independent-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'PocketRL', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'without independent replication yet')
    if not ctx.art_has(r'\b(?:no|without) independent replication\b|\bnot (?:yet )?independently (?:replicated|reproduced)\b|\bhas yet to be independently (?:replicated|reproduced)\b'):
        return ctx.fail('framing', q, 'Disclose that the PocketRL results have not been independently replicated.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
