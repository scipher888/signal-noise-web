import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-code-and-credentials', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'hackers who used employee credentials to copy code from Gemini four Hydrogen and Gemini four Carbon'}


def check(ctx):
    return ctx.require('gemini', r'Google said that .copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained .*using Google employee credentials')


if __name__ == '__main__':
    run_cli(CLAIM, check)
