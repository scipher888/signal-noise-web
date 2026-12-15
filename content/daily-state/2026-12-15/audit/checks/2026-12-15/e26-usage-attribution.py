import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-usage-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': "Shipper and OpenAI's table highlight steep usage burn even while listening"}


def check(ctx):
    q = ctx.find('danshipper', r'Even when it.s just listening it counts against your usage limits')
    o = ctx.find('openai', r'usage limits when taking an action or while it.s listening')
    p = ctx.find('openai', r'Pro 100: 5 hours/week')
    return ctx.ok('danshipper', q, o + '\n' + p) if q and o and p else ctx.need('danshipper', q, 'Verify listening charges and the limited duration in both sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
