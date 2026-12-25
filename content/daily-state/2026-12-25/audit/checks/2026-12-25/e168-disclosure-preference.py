import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e168-disclosure-preference', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI capability index', 'quote': 'sharing clean methodological disclosures alongside external benchmarks beats releasing self-graded scorecards that do not even reconcile earlier numbers on the same page'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'that text still sits on the page, and the update does not reconcile it'), 'Preference about reporting practices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
