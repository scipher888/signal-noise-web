import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-metr-redactions', 'artifact': 'episode', 'type': 'objection', 'story': 'METR review', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent assessment by METR with Anthropic-redacted underlying evidence')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic redacted [^.!?]{0,100}evidence|METR[^.!?]{0,160}(?:redacted|redactions)|company-curated access with heavy redactions') else ctx.fail('framing', q, 'Disclose that Anthropic redacted underlying evidence in METR’s review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
