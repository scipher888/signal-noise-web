import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-cryptographic-impact', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'in ways that affect cryptography'}


def check(ctx):
    return ctx.require('gemini', r'reduce the gap between computational complexity classes in ways that impact cryptography')


if __name__ == '__main__':
    run_cli(CLAIM, check)
