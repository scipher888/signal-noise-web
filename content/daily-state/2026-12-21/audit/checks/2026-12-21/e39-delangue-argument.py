import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-delangue-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'argued the ban hurts legitimate research and concentrates power'}


def check(ctx):
    return ctx.require('anthropic', r'Delangue replied to McCandlish, saying that the move would hurt legitimate AI research', r'accelerating concentration of extreme power and capabilities into fewer hands.*Delangue posted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
