import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-eu-device-qualification', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'in the EU, software informing diagnosis or treatment usually counts as a medical device'}


def check(ctx):
    q = ctx.find('googledeepmind', r'In the EU, software that informs diagnosis or treatment is usually a medical device')
    return ctx.need('googledeepmind', q, 'The X reply supports the attribution, not independent verification of the legal rule.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
