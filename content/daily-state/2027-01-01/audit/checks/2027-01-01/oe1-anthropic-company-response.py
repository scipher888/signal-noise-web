import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-company-response', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic privacy', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'STORY: Anthropic Engineering Head Apologizes')
    if not ctx.art_has(r'\b(?:Rahul )?Patil\b[^.!?]{0,160}\b(?:apologiz\w*|disclos\w*|admitt\w*|pledged)\b|\bAnthropic (?:said|reported|disclosed)\b'):
        return ctx.fail('framing', q, 'Attribute the apology and disclosures to Anthropic engineering leadership.')
    return ctx.ok('framing', q, 'Corporate response is attributed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
