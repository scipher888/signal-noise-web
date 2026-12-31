import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-musk-dispute', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude access', 'quote': 'Elon Musk reportedly disputed the account'}


def check(ctx):
    return ctx.require('gadi_neelesh', r'The New York Times reported that SpaceX secretly used Claude to improve Grok', r'Elon Musk disputed the account, saying: .They did not cut us off, I cut them off')


if __name__ == '__main__':
    run_cli(CLAIM, check)
