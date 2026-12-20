import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-ledger-workflow', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'Dump Claude launched a cancellation ledger inviting users to upload billing screenshots and log estimated yearly savings'}


def check(ctx):
    return ctx.require('mitnc2', r'add your badge to the live ledger', r'Choose a screenshot', r'estimates yearly savings from reported USD prices')


if __name__ == '__main__':
    run_cli(CLAIM, check)
