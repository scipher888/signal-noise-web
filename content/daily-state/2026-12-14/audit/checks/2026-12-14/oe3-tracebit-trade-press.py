import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-tracebit-trade-press', 'artifact': 'episode', 'type': 'objection', 'story': 'Tracebit game traps', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Trade press report summarizing Tracebit.s published experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'BleepingComputer.{0,160}(?:covered|summarized|reported on).{0,120}(?:Tracebit|experiment|test)|(?:Tracebit|experiment|test).{0,150}covered.{0,80}by BleepingComputer') else ctx.fail('framing', q, 'Distinguish trade press coverage from independent testing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
