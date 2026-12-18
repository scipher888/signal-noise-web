import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-google-model-card', 'artifact': 'episode', 'type': 'objection', 'story': 'EmbeddingGemma', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark results come from the EmbeddingGemma for Biomedicine model card')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)company[- ]reported[^.!?]*model card|(?:Google.s|DeepMind.s) model card[^.!?]*(?:reports|benchmark|performance)') else ctx.fail('framing', q, 'Identify performance results as company-reported model-card results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
