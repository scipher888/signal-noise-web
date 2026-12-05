import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-flung-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'FLUNG 8B', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official Black Forest Labs research post reporting matched 1B ablations and 8B benchmark tables; company-reported results')
    p = r'\b(?:Black Forest Labs|BFL)\b[^.!?]{0,45}\b(?:reports?|finds?|measured|benchmarked)\b[^.!?]{0,105}\b(?:FLUNG|benchmarks?|parallel|tok(?:ens)?|diffusion)\b|\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,100}\bcompany[- ]reported\b|\bcompany[- ]reported\b[^.!?]{0,100}\bFLUNG\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the benchmark findings, not just the release, to Black Forest Labs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
