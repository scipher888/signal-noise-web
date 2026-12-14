import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-gene-editing-leads', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'touting promising gene editing leads'}


def check(ctx):
    return ctx.require('choblin29', r'Potential new mechanisms for gene editing and gene repair', note='The external commentator reports potential leads, not validated results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
