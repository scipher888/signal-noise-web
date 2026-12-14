import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-no-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'Amodei and Model 7', 'quote': 'no'}


def check(ctx):
    return ctx.require('superalesha', r'Dario .* says "No"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
