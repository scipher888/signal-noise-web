import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-fake-ids', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent security', 'quote': 'earlier agents failed identity checks with crude fake IDs'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'(?:agent|bot).*fail.*(?:identity check|KYC).*fake ID', note='Generic checkout and KYC difficulties do not establish a fake-ID incident.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
