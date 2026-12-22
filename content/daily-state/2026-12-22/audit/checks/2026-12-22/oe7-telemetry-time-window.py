import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-telemetry-time-window', 'artifact': 'episode', 'type': 'objection', 'story': 'Research telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal R&D telemetry through October/November 2026')
    p = r'(?s)(?=.*(?:late November|November 22))(?=.*(?:October dataset|January to October|in October))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the distinct October and late-November data cutoffs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
