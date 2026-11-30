import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-reported-latency', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Selune', 'quote': 'self-reported 130-microsecond retrieval'}


def check(ctx):
    s = ctx.find('iohk_charles', r'ranking that answers in about 130 microseconds')
    if s and ctx.absent('iohk_charles', r'ranking that answers in 130 microseconds'): return ctx.fail('iohk_charles', s, 'The creator says about 130, not an unqualified 130.')
    return ctx.require('iohk_charles', r'ranking that answers in 130 microseconds', r'retrieval latencies.*self-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
