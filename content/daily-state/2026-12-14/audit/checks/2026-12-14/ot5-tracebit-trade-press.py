import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-tracebit-trade-press', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Tracebit video game test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Trade press report summarizing Tracebit.s published experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|game tests).{0,500}BleepingComputer (?:reported|summarized|covered)|BleepingComputer.{0,150}(?:summary|coverage|report).{0,130}(?:Tracebit|experiment|test)') else ctx.fail('framing', q, 'Distinguish BleepingComputer’s reporting from a separate experiment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
