import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-metr-independence', 'artifact': 'episode', 'type': 'objection', 'story': 'METR review', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent assessment by METR with Anthropic-redacted underlying evidence')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent|outside|external) (?:assessment|evaluation|review|evaluator) (?:from |by )?METR|METR[^.!?]{0,100}(?:independent|outside|external) (?:assessment|evaluation|review|evaluator)') else ctx.fail('framing', q, 'Identify METR’s evaluation as independent despite limits on access and disclosure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
