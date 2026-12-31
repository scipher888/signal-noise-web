import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-weights-not-confirmed', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini code breach', 'quote': 'Google has not confirmed whether model weights were taken'}


def check(ctx):
    return ctx.require('gemini', r'extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed', r'speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights', r'Google didn’t respond to The Verge’s request for comment on exactly what was taken')


if __name__ == '__main__':
    run_cli(CLAIM, check)
