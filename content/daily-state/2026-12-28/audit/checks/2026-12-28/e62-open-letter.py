import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-open-letter', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'Fateev citing a December eleventh open letter from three hundred forty-seven cryptographers warning that restricting defenders while attackers use other models hands attackers an advantage'}


def check(ctx):
    return ctx.require('superalesha2', r'347 cryptographers.*signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
