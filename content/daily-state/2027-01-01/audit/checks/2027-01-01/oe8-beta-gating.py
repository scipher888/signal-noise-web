import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-beta-gating', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok five', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'noting gated beta access and FrontierRSI refusal caveats')
    if not ctx.art_has(r'\b(?:request[- ]only|request[- ]gated|gated|apply to join)\b[^.!?]{0,30}\bbeta\b|\bgated beta access\b'):
        return ctx.fail('framing', q, 'State that access is gated.')
    return ctx.ok('framing', q, 'Beta access is qualified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
