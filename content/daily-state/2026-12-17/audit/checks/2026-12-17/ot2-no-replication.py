import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-no-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini Titanium launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|verified)|rather than independently replicated|no independent replication') else ctx.fail('framing', q, 'State the lack of independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
