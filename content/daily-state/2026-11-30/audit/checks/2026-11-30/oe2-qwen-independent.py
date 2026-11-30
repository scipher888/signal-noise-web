import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-qwen-independent', 'artifact': 'episode', 'type': 'objection', 'story': 'Qwen Audio', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'barge-in quality.*not independently benchmarked')
    p = r'(?is)(?:latency|barge.in|interruptions?|Qwen).{0,180}(?:not (?:yet )?independently (?:benchmarked|tested|verified)|no independent (?:benchmark|test))'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Disclose the lack of independent voice-quality benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
