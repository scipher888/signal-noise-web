import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-survey-company-run', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic public survey', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-conducted survey report and consented transcript release')
    return ctx.ok('framing', q) if ctx.art_has(r'company-(?:run|conducted|reported) (?:October )?survey|survey (?:run|conducted) by Anthropic') else ctx.fail('framing', q, 'Identify the survey as company-conducted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
