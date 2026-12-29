import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-interest-form', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'the verification form was later clarified as an expression of interest'}


def check(ctx):
    return ctx.require('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')


if __name__ == '__main__':
    run_cli(CLAIM, check)
