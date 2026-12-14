import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-six-games', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'Tracebit planted six video games'}


def check(ctx):
    return ctx.require('nethack', r'test was designed by cybersecurity threat deception company Tracebit', r'The researchers planted six video games')


if __name__ == '__main__':
    run_cli(CLAIM, check)
