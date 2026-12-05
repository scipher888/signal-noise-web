import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-atlantic-preprint', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Atlantic-CC dataset', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\bpreprint\b[\s\S]{0,210}\b(?:Atlantic-CC|Stanford-led|curation cascade)\b|\b(?:Atlantic-CC|Stanford-led|curation cascade)\b[\s\S]{0,150}\bpreprint\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Atlantic-CC paper as a preprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
