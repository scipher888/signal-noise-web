import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-viral-traps', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'a viral experiment trapping AI cyberattackers in retro video games'}


def check(ctx):
    return ctx.require('nethack', r'Tracebit.*modeled after Tetris.*trap them in gameplay loops', r'went viral|viral experiment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
