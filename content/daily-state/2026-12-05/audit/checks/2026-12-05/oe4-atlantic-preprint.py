import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-atlantic-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'Atlantic-CC', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\b(?:Stanford-led|Atlantic-CC|Generative Curation)\b[^.!?]{0,130}\bpreprint\b|\bpreprint\b[^.!?]{0,130}\b(?:Stanford-led|Atlantic-CC|Generative Curation)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Atlantic-CC paper as a preprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
