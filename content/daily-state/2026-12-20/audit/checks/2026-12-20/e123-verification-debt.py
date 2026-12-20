import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-verification-debt', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily briefing', 'quote': "today's friction comes down to verification debt"}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis, not a directly testable causal finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
