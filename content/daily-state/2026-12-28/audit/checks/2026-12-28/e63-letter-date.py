import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-letter-date', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'December eleventh'}


def check(ctx):
    return ctx.require('superalesha2', r'signed an open letter on December 11th')


if __name__ == '__main__':
    run_cli(CLAIM, check)
