import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e169-unreconciled-scorecard', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'self-graded scorecards that do not even reconcile earlier numbers on the same page'}


def check(ctx):
    return ctx.require('openai2', r'company-reported claim of faster progress, not independently verified proof', r'that text still sits on the page, and the update does not reconcile it with the new numbers', note='Company-reported does not mean all underlying tests are proprietary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
