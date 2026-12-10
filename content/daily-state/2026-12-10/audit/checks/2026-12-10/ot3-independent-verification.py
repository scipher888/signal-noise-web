import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-independent-verification', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI resource use', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    if not ctx.art_has(r'\b(?:not|rather than|without|no)\s+(?:an?\s+)?independent\s+(?:third[- ]party\s+)?(?:replication|audit)\b'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
