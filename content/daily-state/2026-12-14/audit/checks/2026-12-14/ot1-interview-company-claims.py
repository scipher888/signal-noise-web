import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-interview-company-claims', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic risk update', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'statements by Amodei are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Amodei.{0,100}(?:told 60 Minutes|answered no|said no)|(?:Amodei|60 Minutes).{0,180}company.reported') else ctx.fail('framing', q, 'Attribute the interview assertion to Amodei.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
