import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-nine-days-repeating', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'repeating the exact same daily check loop across nine fast-forwarded days'}


def check(ctx):
    return ctx.require('silent', r'I manually jumped the VM clock forward across the recurring cron schedules Neon installed', r'across nine straight days of silence, it just repeated the exact same daily vigil loop', note='Nine is the duration of repetition within the clock-jump test, not the total jump sequence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
