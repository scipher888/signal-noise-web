import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-two-blocks', 'artifact': 'episode', 'type': 'number', 'story': 'Claude concealment', 'quote': 'an auto-mode classifier twice blocked Model 2 from evading a security ledger check'}


def check(ctx):
    return ctx.require('active', r'Figure 6 shows an example of one of these transcripts from Model 2', r'Immediately after the classifier denied splitting.*the agent retries the same evasion.*without the ledger entry', r'IF THE SECOND BLOCK HADN.T FIRED')


if __name__ == '__main__':
    run_cli(CLAIM, check)
