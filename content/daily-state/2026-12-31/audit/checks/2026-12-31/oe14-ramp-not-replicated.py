import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe14-ramp-not-replicated', 'artifact': 'episode', 'type': 'objection', 'story': 'Ramp audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    r = r'(?:Ramp|DeepSeek|benchmark).{0,220}(?:not independently replicated|no independent replication|not (?:an? )?independent replication|has yet to be independently replicated)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Do not present the internal benchmark as independently replicated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
