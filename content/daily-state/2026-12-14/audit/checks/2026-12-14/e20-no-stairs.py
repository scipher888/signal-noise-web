import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-no-stairs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'An impossible NetHack level with no stairs'}


def check(ctx):
    return ctx.require('nethack', r'NetHack.*no stairs', note='No exit does not establish that there were no stairs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
