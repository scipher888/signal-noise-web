import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-page-citation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Conjectures', 'quote': "an X post cited page forty-nine of Anthropic's technical paper"}


def check(ctx):
    return ctx.require('kimmonismus', r'numbers buried on page 49 of the paper', r'citing figures from Anthropic.s own technical paper')


if __name__ == '__main__':
    run_cli(CLAIM, check)
