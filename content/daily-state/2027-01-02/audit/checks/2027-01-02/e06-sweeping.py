import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-sweeping', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok terms', 'quote': 'sweeping consumer license terms for Grok five'}


def check(ctx):
    return ctx.need('grok5', ctx.find('grok5', r'irrevocable, perpetual, transferable'), 'Sweeping is an editorial judgment; the terms cover consumer services, not just Grok 5.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
