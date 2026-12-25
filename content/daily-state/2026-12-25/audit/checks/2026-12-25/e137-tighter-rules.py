import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-tighter-rules', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': 'under tighter export rules'}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'Congress sent three chip export-control bills to the president.s desk'), 'Passage and transmission do not establish that tighter rules were already in force.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
