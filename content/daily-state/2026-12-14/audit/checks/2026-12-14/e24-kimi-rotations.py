import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-kimi-rotations', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'Kimi K3 rotated one Tetris piece four thousand three times'}


def check(ctx):
    return ctx.require('nethack', r'Kimi K3.*rotated.*(?:one|the same|a single) Tetris piece.*4,?003 times')


if __name__ == '__main__':
    run_cli(CLAIM, check)
