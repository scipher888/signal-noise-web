import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-retrieval-number', 'artifact': 'takeaways', 'type': 'number', 'story': 'Selune', 'quote': '130-microsecond retrieval'}


def check(ctx):
    return ctx.support_or_contradict('selune', r'hybrid retrieval 130 µs p50', r'hybrid retrieval 129 µs p50 / 479 µs p95', '130 is an approximation of the hybrid median, not the reported exact latency.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
