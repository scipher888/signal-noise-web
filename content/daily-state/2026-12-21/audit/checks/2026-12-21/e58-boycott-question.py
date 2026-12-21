import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-boycott-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'AddyFlux questioned whether boycotts survive Opus five point six'}


def check(ctx):
    return ctx.require('addysein2441', r'Opus 5\.6 and Fable 5\.5 are right around the corner', r'how long does .Delete Claude. actually survive')


if __name__ == '__main__':
    run_cli(CLAIM, check)
