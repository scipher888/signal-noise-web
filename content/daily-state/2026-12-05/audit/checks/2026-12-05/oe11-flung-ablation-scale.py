import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-flung-ablation-scale', 'artifact': 'episode', 'type': 'objection', 'story': 'FLUNG 8B', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'reporting matched 1B ablations and 8B benchmark tables')
    p = r'\b(?:matched|controlled|ablation)\b[^.!?]{0,100}\b(?:1B|one billion|1 billion)\b[^.!?]{0,100}\b(?:parallel|decoding|diffusion|FLUNG)\b|\b(?:parallel|decoding|diffusion|FLUNG)\b[^.!?]{0,100}\b(?:1B|one billion|1 billion)\b[^.!?]{0,100}\b(?:matched|controlled|ablation)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish the matched 1B parallel-decoding ablation from the 8B benchmark results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
