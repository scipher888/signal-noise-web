import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-retrieval', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': 'self-reported at roughly one hundred thirty microseconds per lookup'}


def check(ctx):
    return ctx.require('iohk_charles', r'one ranking that answers in about 130 microseconds', r'retrieval latencies, proof goals, and test counts are self-reported', note='The creator rounds hybrid retrieval latency; this is not graph-only latency or a worst-case bound.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
