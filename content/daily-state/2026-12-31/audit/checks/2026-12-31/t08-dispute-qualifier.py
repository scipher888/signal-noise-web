import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-dispute-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude access', 'quote': 'reportedly'}


def check(ctx):
    return ctx.require('gadi_neelesh', r'Elon Musk disputed the account, saying:', r'Independent X thread summarizing recent filings and developer claims', note='The supplied evidence is a secondary account, not Musk’s original statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
