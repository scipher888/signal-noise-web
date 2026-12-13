import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-regulatory-limits', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI governance', 'quote': 'You cannot regulate local intelligence back inside corporate fences once trillion-parameter models fit on budget consumer hardware'}


def check(ctx):
    return ctx.need(None, None, 'Policy prediction, not a result established by a hardware demonstration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
