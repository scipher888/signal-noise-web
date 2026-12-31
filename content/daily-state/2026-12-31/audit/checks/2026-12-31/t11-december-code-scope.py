import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-december-code-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini code breach', 'quote': "the December breach of Google's Gemini four Hydrogen and Carbon code"}


def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th', r'Google said that .copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained')


if __name__ == '__main__':
    run_cli(CLAIM, check)
