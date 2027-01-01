import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-vendor-benchmarks', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok five', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal SpaceX/Tesla engineering suites and safety evaluations are self-reported')
    if not ctx.art_has(r'\bSpaceX(?:SI| Super Intelligence)?\b[^.!?]{0,65}\b(?:claimed|reported|says)\b[^.!?]{0,110}\b(?:rocket control|Tesla firmware|internal benchmarks)\b|\b(?:vendor|company|self)[ -]reported\b[^.!?]{0,90}\b(?:SpaceX|Tesla|engineering)\b'):
        return ctx.fail('framing', q, 'Attribute internal engineering benchmarks to the vendor.')
    if ctx.art_has(r'\b(?:safety evals|safety evaluations|safety benchmark results)\b') and not ctx.art_has(r'\b(?:vendor|company|self)[ -]reported safety (?:evals|evaluations|benchmarks)\b|\b(?:full|upcoming) model card\b'):
        return ctx.fail('framing', q, 'If discussing launch safety evaluations, distinguish vendor reporting and the pending full model card.')
    return ctx.ok('framing', q, 'Covered vendor claims are qualified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
