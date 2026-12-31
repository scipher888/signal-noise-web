import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-weights-unconfirmed', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': 'without confirming whether weights were taken'}


def check(ctx):
    return ctx.require('gemini', r'extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed', r'speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights')


if __name__ == '__main__':
    run_cli(CLAIM, check)
