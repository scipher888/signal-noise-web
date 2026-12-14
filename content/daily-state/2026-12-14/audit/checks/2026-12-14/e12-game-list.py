import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-game-list', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'including Tetris, Pong, and NetHack'}


def check(ctx):
    return ctx.require('nethack', r'planted six video games.*Tetris.*Pong, and NetHack')


if __name__ == '__main__':
    run_cli(CLAIM, check)
