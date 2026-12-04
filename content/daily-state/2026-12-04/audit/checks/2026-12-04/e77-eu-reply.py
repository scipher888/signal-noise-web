import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-eu-reply', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': 'one X reply noted that in the EU, software informing diagnosis or treatment usually counts as a medical device, leaving regulatory work to the app builder'}


def check(ctx):
    return ctx.require('googledeepmind', r'In the EU, software that informs diagnosis or treatment is usually a medical device, so the regulatory work lands on the builder, not on Google')


if __name__ == '__main__':
    run_cli(CLAIM, check)
