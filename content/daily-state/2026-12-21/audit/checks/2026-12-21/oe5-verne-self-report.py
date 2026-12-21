import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-verne-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'DeClaude backlash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'self-reported cancellation essay; billing figures are author-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)Verne.{0,100}(?:said|wrote|reported|says).{0,150}(?:cancel|spen[dt])|(?:self|author)[- ]reported.{0,100}(?:Verne|billing|spend|cancell?ation)') else ctx.fail('framing', q, 'Attribute Verne’s cancellation and spending to his own account.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
