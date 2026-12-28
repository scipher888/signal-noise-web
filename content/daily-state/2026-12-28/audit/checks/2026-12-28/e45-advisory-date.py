import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-advisory-date', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'December second'}


def check(ctx):
    return ctx.require('gemini', r'December 2 advisory')


if __name__ == '__main__':
    run_cli(CLAIM, check)
