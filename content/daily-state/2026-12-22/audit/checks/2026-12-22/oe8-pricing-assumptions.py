import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-pricing-assumptions', 'artifact': 'episode', 'type': 'objection', 'story': 'Research telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Anthropic notes assumptions around internal model pricing')
    p = r'(?:assum(?:ed|ptions?)|estimat(?:ed|es)|prox(?:y|ies)).{0,100}(?:internal model pric|public list pric|public model|production counterpart)|(?:internal|prerelease) models.{0,100}(?:mapped|priced using|assigned).{0,80}(?:public|production|list pric)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'API list prices alone do not disclose the pricing assumptions for unpriced internal models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
