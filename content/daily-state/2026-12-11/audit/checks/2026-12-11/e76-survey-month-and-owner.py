import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-survey-month-and-owner', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic public survey', 'quote': 'a company-run October survey'}


def check(ctx):
    return ctx.require('anthropic2', r'In October 2026, we interviewed 490,074 people') if ctx.find('framing', r'Company-conducted survey report') else ctx.need('framing', None, 'Check who conducted the survey.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
