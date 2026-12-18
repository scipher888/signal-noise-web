import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-google-first-party', 'artifact': 'episode', 'type': 'objection', 'story': 'EmbeddingGemma', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product and research blog post')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)(?:Google|DeepMind) (?:reports|says|announced|released)|company[- ]reported[^.!?]*Google') else ctx.fail('framing', q, 'Identify Google DeepMind as the first-party source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
