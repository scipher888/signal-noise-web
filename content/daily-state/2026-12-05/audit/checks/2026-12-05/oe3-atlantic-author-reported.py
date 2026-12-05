import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-atlantic-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Atlantic-CC', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\b(?:Atlantic-CC|curation|curator|cascade|preprint)\b[^.!?]{0,110}\b(?:authors?|researchers?|team)\b[^.!?]{0,70}\b(?:report(?:ed|s)?|found|measured)\b|\b(?:author[- ]reported|the preprint reports)\b[^.!?]{0,110}\b(?:Atlantic-CC|curation|cascade|tokens|bits per byte)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the Atlantic-CC results to the authors or their preprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
