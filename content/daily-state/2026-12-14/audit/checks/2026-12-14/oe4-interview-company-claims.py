import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-interview-company-claims', 'artifact': 'episode', 'type': 'objection', 'story': 'Amodei and Model 7', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'statements by Amodei are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Amodei.{0,100}(?:answered no|said no|told 60 Minutes|argued on 60 Minutes)|(?:Amodei|60 Minutes).{0,180}company.reported') else ctx.fail('framing', q, 'Attribute interview assertions to Amodei rather than presenting them as independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
