import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-cellgemma-model-card-provenance', 'artifact': 'episode', 'type': 'objection', 'story': 'CellGemma', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Developer-reported model card under Apache 2\.0 license')
    if not ctx.art_has(r'\b(?:Google )?DeepMind(?:.s)? (?:own )?model card\b|\bdeveloper[- ]reported model card\b|\bCellGemma(?:.s)? model card\b'):
        return ctx.fail('framing', q, 'Identify the technical model-card claims as coming from CellGemma’s developer documentation.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
