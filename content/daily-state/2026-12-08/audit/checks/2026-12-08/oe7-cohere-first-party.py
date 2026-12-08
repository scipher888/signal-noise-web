import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-cohere-first-party', 'artifact': 'episode', 'type': 'objection', 'story': 'Cohere Transcribe', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'First-party Cohere launch blog.*company-reported evaluations')
    if not ctx.art_has(r'(?i)(?:Cohere.s own|Cohere.s internal|Cohere[- ]reported) (?:benchmarks|tests|evaluations)|(?:in|according to) Cohere.s (?:benchmarks|tests|evaluations)|Cohere (?:reports|reported).{0,100}(?:benchmark|throughput|word error rate)'):
        return ctx.fail('framing', q, 'Attribute benchmark and throughput claims to Cohere rather than presenting them as independent findings.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
