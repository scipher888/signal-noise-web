import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-exit-notice', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'ninety-day exit windows opening early next year'}


def check(ctx):
    q = ctx.find('ric_rtp', r'either side can cancel on 90 days\x27 notice')
    return ctx.fail('ric_rtp', q, 'Ninety days is the required notice, not the length of an exit window.') if q else ctx.need('ric_rtp', None, 'Cancellation terms not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
