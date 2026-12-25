import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-nvidia-executive-source', 'artifact': 'episode', 'type': 'objection', 'story': 'Nvidia pivot', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'single-source executive statements')
    return ctx.ok('framing', q) if ctx.art_has(r'single[- ]source|(?:Huang.{0,55}No Priors|No Priors.{0,80}Huang.s? (?:declaration|statement|claim))') else ctx.fail('framing', q, 'Present the plan as Huang’s interview statement, not independently verified implementation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
