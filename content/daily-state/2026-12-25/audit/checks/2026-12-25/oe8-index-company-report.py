import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-index-company-report', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI capability index', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported internal benchmark curve')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|OpenAI (?:says|reports|reported) (?:its|a) (?:top score|highest score|capabilit\w+|\d+[- ]point)') else ctx.fail('framing', q, 'Label the capability gain as company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
