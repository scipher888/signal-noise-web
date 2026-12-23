import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-metr-access', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent third-party embedded assessment by METR with broad internal Anthropic access')
    present = ctx.art_has(r'independent|third.party|external') and ctx.art_has(r'embedded') and ctx.art_has(r'broad (?:internal )?access|over one hundred million Anthropic transcripts|over 100 million Anthropic transcripts')
    return ctx.ok('framing', q) if present else ctx.fail('framing', q, 'Identify the audit as independent and embedded, with broad internal access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
