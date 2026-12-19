import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-ultra-price', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Helium', 'quote': "Google's two-hundred-dollar Ultra plan"}


def check(ctx):
    return ctx.require('semianalysis_', r'Google AI Ultra.s usage limit.*52x the \$200 price')


if __name__ == '__main__':
    run_cli(CLAIM, check)
