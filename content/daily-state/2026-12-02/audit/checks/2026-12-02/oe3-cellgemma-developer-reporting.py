import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-cellgemma-developer-reporting', 'artifact': 'episode', 'type': 'objection', 'story': 'CellGemma', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Lab-reported overview; benchmark results across 32 evaluations are developer-reported')
    if not ctx.art_has(r'\bDeepMind reports (?:it|CellGemma)\b|\b(?:developer|lab|DeepMind)[- ]reported\b.{0,65}\b(?:CellGemma|benchmarks?|evaluations)\b|\baccording to (?:Google )?DeepMind(?:.s model card)?\b'):
        return ctx.fail('framing', q, 'Attribute CellGemma’s benchmark evidence to its developer, Google DeepMind.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
