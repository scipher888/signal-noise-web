import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-signatory-count', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'three hundred forty-seven cryptographers'}


def check(ctx):
    return ctx.require('superalesha2', r'347 cryptographers.*signed an open letter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
