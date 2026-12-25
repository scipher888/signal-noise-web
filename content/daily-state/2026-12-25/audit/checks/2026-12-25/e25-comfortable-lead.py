import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-comfortable-lead', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'Google leads comfortably'}


def check(ctx):
    return ctx.need('kimmonismus', ctx.find('kimmonismus', r'Google is leading by a good margin'), 'This is the commentator’s assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
