import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-nvidia-company-roadmap', 'artifact': 'episode', 'type': 'objection', 'story': 'Nvidia strategy', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'company-reported roadmap')
    if not ctx.art_has(r'\b(?:company[- ]reported|Huang (?:said|described|laid out)|according to (?:Nvidia|Huang))\b[^.!?]{0,220}\b(?:Nvidia|Nemotron|plans?|rent(?:al|ing)?|models?)\b'):
        return ctx.fail('framing', q, 'Identify Nvidia’s strategy as a company-reported roadmap from Huang.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
