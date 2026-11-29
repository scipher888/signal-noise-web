import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-secondary-parliament-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'News report summarizing UK House of Commons committee chair')
    has = ctx.art_has(r'(?is)(?:according to|as reported by) The Decoder|The Decoder.{0,50}(?:reports|reported|summari[sz]es).{0,100}(?:Byrne|letter|Parliament|METR)|(?:news|secondary) report(?:ing)?.{0,60}(?:letter|Parliament|METR)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Attribute the parliamentary account to secondary reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
