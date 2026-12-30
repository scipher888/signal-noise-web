import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-google-company-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Google intrusion', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported incident disclosure')
    p = r'\b(?:Google (?:said|says|reports?|disclosed)|according to Google|company[- ]reported)\b[^.!?\n]{0,180}\b(?:intrusion|breach|attacker|testing environment)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Google as the source of the incident report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
