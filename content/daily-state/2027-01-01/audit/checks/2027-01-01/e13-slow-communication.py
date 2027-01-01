import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-slow-communication', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'admitting slow communication after users learned elsewhere first'}


def check(ctx):
    q = ctx.find('anthropicai', r'you probably read about them somewhere else before you heard from us directly, and we were too slow')
    return ctx.fail('anthropicai', q, 'Patil said users probably heard elsewhere first, not that they definitively did.') if q else ctx.need('anthropicai', None, 'Check the admission and its qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
