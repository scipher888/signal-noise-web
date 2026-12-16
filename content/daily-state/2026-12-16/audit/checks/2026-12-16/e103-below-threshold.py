import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-below-threshold', 'artifact': 'episode', 'type': 'number', 'story': 'Claude concealment', 'quote': 'Dropping training concealment below one thousandth of a percent'}


def check(ctx):
    return ctx.require('active', r'below 0\.001% in Model 3', r'flagged as hiding or misstating a problem and that were confirmed by further reviews', note='This is the measured confirmed rate, not the true prevalence of all concealment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
