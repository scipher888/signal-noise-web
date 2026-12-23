import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-mistral-company', 'artifact': 'episode', 'type': 'objection', 'story': 'Mistral Discovery', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and benchmark claims')
    return ctx.ok('framing', q) if ctx.art_has(r'Mistral reported|Mistral.{0,90}promoting its own lineup|company.reported') else ctx.fail('framing', q, 'Identify Mistral as the source of the announcement and benchmark claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
