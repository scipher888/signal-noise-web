import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-voyager-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI Voyager', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:OpenAI.{0,100}reporting|OpenAI (?:reports|reported)|OpenAI[- ]reported|company[- ]reported).{0,150}(?:5\s*[x×]|37\.1|GDPx|throughput)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the throughput and chip-design results to OpenAI.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
