import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-x-critics', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'On X, Choblin and Alexey Fateev warned that the rules block complexity math like P versus NP'}


def check(ctx):
    a = ctx.find('choblin29', r'blocking Gemini from helping prove math like P = NP')
    b = ctx.find('superalesha2', r'ban computational complexity mathematics \(yes, P vs NP\)')
    if a and b:
        return ctx.ok('choblin29', a, 'Fateev also wrote: ' + b + ' This checks what they warned, not the actual scope of the policy.')
    return ctx.need('choblin29', a, 'Verify both attributions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
