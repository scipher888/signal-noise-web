import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-review-upper-bound', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'under one hundredth of a percent'}


def check(ctx):
    q = ctx.find('metr2', r'roughly 0\.004[–-]0\.01% of actions flagged by the first stage')
    return ctx.fail('metr2', q, 'The reported range reaches approximately 0.01%; it does not establish a strict upper bound below that.') if q else ctx.need('metr2', None, 'Check the review-rate bounds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
