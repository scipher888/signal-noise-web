import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-math-headcount', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'twenty-five Fields Medalists plus Terence Tao'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics'), 'Check the signatory list before counting Tao as an additional distinct person.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
