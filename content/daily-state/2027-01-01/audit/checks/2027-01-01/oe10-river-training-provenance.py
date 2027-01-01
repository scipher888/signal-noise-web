import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-river-training-provenance', 'artifact': 'episode', 'type': 'objection', 'story': 'River one', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'training efficiency and base-to-base evals are company-reported')
    if not ctx.art_has(r'\b(?:River(?: AI)? (?:says|reports|estimates)|according to River(?: AI)?|company[- ]reported)\b[^.!?]{0,180}\b(?:utilization|MFU|compute cost|training efficiency|market compute|GPU time)\b|\b(?:utilization|MFU|training efficiency|market compute)\b[^.!?]{0,75}\b(?:company[- ]reported|according to River)\b'):
        return ctx.fail('framing', q, 'Attribute training efficiency and compute estimates to River.')
    return ctx.ok('framing', q, 'Training figure provenance is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
