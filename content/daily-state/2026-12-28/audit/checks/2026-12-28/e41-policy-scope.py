import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-policy-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'the safeguards block using Gemini to break widely used encryption, weaken hardness assumptions, or narrow gaps between complexity classes in ways that affect cryptography'}


def check(ctx):
    return ctx.require('gemini', r'intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography', note='Supports the intended block, not a guarantee of enforcement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
