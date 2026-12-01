import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-truss-no-independent-benchmark', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Truss', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported, not independently benchmarked')
    if not ctx.art_has(r'\b(?:not independently benchmarked|no independent benchmarks?|without independent benchmark(?:s|ing)?|hasn.t been independently benchmarked|independent benchmarks? (?:are|is) (?:missing|not available))\b'):
        return ctx.fail('framing', q, 'Carry the lack of independent benchmarks for Truss’s author-reported claims.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
