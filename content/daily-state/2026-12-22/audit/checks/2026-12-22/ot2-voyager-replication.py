import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-voyager-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI Voyager', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:Voyager|GPT-Ada|37\.1|RISC[-‑]V).{0,170}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Voyager|GPT-Ada)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the independent-replication caveat for Voyager benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
