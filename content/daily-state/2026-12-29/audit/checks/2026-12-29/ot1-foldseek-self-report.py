import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-foldseek-self-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Foldseek patent filings', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'News report synthesizing Steinegger.s public statements')
    return ctx.ok('framing', q) if ctx.art_has(r'Steinegger[^.!?]{0,100}\b(?:says|said|reports|reported|told|described)\b|according to (?:Martin )?Steinegger') else ctx.fail('framing', q, 'Attribute the wait and prompt interruptions to Steinegger’s account.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
