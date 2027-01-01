import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-beta-gating', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Grok 5 beta', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'noting gated beta access')
    if not ctx.art_has(r'\b(?:request[- ]only|request[- ]gated|gated) beta\b|\bgated access\b'):
        return ctx.fail('framing', q, 'State that beta access is gated.')
    return ctx.ok('framing', q, 'Beta access caveat is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
