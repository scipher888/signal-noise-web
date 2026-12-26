import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-strict-review-rate', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'Auditing less than one hundredth of a percent of flagged actions'}


def check(ctx):
    q = ctx.find('metr2', r'roughly 0\.004[–-]0\.01% of actions flagged by the first stage')
    return ctx.fail('metr2', q, 'The approximate range reaches 0.01%; it does not establish strictly less than 0.01%.') if q else ctx.need('metr2', None, 'Check the reported range.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
