import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot10-ergo-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Offline Ergo demo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independently replicated')
    if not ctx.art_has(r'not (?:yet )?independently replicated|no independent replication|awaits independent replication'):
        return ctx.fail('framing', q, 'Disclose that the demo has not been independently replicated.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
