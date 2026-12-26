import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-ling-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Ling-3.3-flash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Developer-reported model card and benchmark scores under MIT license')
    if not q:
        return ctx.need('framing', None, 'Find model-card provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:model card (?:reports|claims)|developer[- ]reported|company[- ]reported|self[- ]reported gains|inclusionAI reports)') else ctx.fail('framing', q, 'Label the benchmark scores as developer-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
