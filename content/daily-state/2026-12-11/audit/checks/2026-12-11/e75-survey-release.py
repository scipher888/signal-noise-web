import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-survey-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic public survey', 'quote': 'Anthropic Institute released a company-run October survey of four hundred ninety thousand people across one hundred eighty countries, alongside over one hundred eighty-seven thousand public transcripts'}


def check(ctx):
    if ctx.find('anthropicai', r'nearly half a million people in 180 countries') and ctx.find('framing', r'Company-conducted survey report and consented transcript release'):
        return ctx.require('anthropic2', r'In October 2026, we interviewed 490,074 people', r'187,098 people from this study made their full interviews available', note='490,000 is rounded; the official X account supplies the country count.')
    return ctx.need('anthropicai', None, 'Check country count and company attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
