import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-luminabench', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': "LuminaBench flagged Google's admission of false refusals"}


def check(ctx):
    return ctx.require('luminabench', r'Google says normal maths will still work, though they admit it will cause false refusals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
