import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-hono-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Hono v5 release', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent benchmark replication')
    if not ctx.art_has(r'(?is)(?:Hono|Agent DX).{0,180}(?:not(?: yet)? (?:been )?independently replicated|no independent replication)'):
        return ctx.fail('framing', q, 'State that the Hono benchmark results were not independently replicated.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
