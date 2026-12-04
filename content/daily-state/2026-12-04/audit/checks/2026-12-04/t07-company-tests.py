import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-company-tests', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'in company tests'}


def check(ctx):
    return ctx.require('mistral', r'We benchmarked the Armadillo architecture, on which Crashtral is based', r'our model is more accurate than every baseline of the same size')


if __name__ == '__main__':
    run_cli(CLAIM, check)
