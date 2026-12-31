import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-allegations-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'its claims remain unproven allegations'}


def check(ctx):
    return ctx.require('anthropic', r'The complaint contains allegations only; no findings have been made')


if __name__ == '__main__':
    run_cli(CLAIM, check)
