import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-launch-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Astra launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and internal benchmark figures')
    p = r'company[- ]reported|OpenAI (?:says|reports|announced)|according to OpenAI|OpenAI.s internal tests'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Label OpenAI’s launch and internal results as company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
