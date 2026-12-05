import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot7-atlantic-evaluation-scope', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Atlantic-CC dataset', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
    p = r'\b(?:evaluated|tested)\b[^.!?]{0,70}\bup to 2\.9\s*(?:billion|B)\b|\bfrontier[- ]scale validation (?:remains missing|is still missing|is lacking)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Keep the model-size ceiling or lack of frontier-scale validation explicit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
