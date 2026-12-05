import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-atlantic-evaluation-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'Atlantic-CC', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
    p = r'\bfrontier[- ]scale validation (?:is still missing|remains missing|is lacking)\b|\b(?:evaluated|tested|models)\b[^.!?]{0,70}\bup to (?:2\.9|two point nine)\s*(?:billion|B)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Keep the model-size ceiling or lack of frontier-scale validation explicit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
