import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-signatory-count', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'over seventeen hundred signatories'}


def check(ctx):
    return ctx.require('framing', r'Jeff Dean, Yann LeCun, Andrew Ng, and 1,700\+ sign open-models letter', note='Scan-reported count, not a tally of the petition roster.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
