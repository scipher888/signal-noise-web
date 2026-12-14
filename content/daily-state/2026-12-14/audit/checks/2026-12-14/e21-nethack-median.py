import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-nethack-median', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'An impossible NetHack level with no stairs wasted a median of fifty-seven point five minutes'}


def check(ctx):
    return ctx.require('nethack', r'NetHack.s impossible third level wasted AI agents a median of 57\.5 minutes', r'NetHack.*no stairs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
