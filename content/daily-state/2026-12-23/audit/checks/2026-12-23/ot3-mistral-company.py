import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-mistral-company', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Mistral Discovery', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and benchmark claims')
    return ctx.ok('framing', q) if ctx.art_has(r'Mistral (?:launched|announced)[^.!?]{0,110}claiming|Mistral (?:claims|reported)|company.reported') else ctx.fail('framing', q, 'Attribute Mistral’s benchmark claims to the company.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
