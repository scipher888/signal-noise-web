import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-secondary-parliament-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR report request', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'News report summarizing UK House of Commons committee chair')
    has = ctx.art_has(r'(?is)(?:according to|as reported by) The Decoder|The Decoder.{0,50}(?:reports|reported|summari[sz]es).{0,100}(?:Byrne|letter|Parliament|METR)|(?:news|secondary) report(?:ing)?.{0,60}(?:letter|Parliament|METR)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the parliamentary story as secondary reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
