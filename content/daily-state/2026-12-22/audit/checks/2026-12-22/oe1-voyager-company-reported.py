import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-voyager-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Voyager', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:OpenAI (?:reports|says|estimates)|OpenAI[- ]reported|company[- ]reported).{0,180}(?:throughput|RISC[-‑]V|benchmark|GDPx)|(?:throughput|RISC[-‑]V|benchmark|GDPx).{0,180}(?:OpenAI[- ]reported|reported by OpenAI|not independently replicated)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Voyager benchmark claims as OpenAI’s internal/partner results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
