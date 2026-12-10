import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-two-years', 'artifact': 'episode', 'type': 'comparison', 'story': 'Efficiency comparisons', 'quote': 'sits right where language models were two years ago'}


def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago')


if __name__ == '__main__':
    run_cli(CLAIM, check)
