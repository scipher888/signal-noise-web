import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-widely-used', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'widely used encryption'}


def check(ctx):
    return ctx.require('gemini', r'prevent using Gemini to break widely used cryptographic schemes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
