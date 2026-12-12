import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-aa-independent', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Astra benchmarks', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent benchmarking report by Artificial Analysis')
    p = r'independent[^.!?]{0,70}Artificial Analysis|Artificial Analysis[^.!?]{0,70}independent'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Artificial Analysis as the independent benchmark source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
