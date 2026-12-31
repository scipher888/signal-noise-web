import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-verge-ft-breach', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini code breach', 'quote': "The Verge reports via the Financial Times that the FBI is investigating the December breach of Google's Gemini four Hydrogen and Carbon code"}


def check(ctx):
    return ctx.require('gemini', r'The FBI is reportedly investigating the cyberattack against Google', r'the Financial Times reports that Google is working with the agency.*Gemini 4 Hydrogen and Carbon', r'The attack took place on December 24th and 25th', r'copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained')


if __name__ == '__main__':
    run_cli(CLAIM, check)
