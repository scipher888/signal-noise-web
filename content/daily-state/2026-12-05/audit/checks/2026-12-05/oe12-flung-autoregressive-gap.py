import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-flung-autoregressive-gap', 'artifact': 'episode', 'type': 'objection', 'story': 'FLUNG 8B', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'remaining gap behind autoregressive baselines like OLMo 3 7B')
    p = r'\b(?:FLUNG|Black Forest Labs)\b[^.!?]{0,100}\b(?:trails?|lags?|behind|gap)\b[^.!?]{0,110}\b(?:autoregressive|OLMo 3)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the remaining gap to autoregressive baselines.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
