import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-company-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic pretraining restrictions', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported policy and training announcement by Anthropic')
    if not ctx.art_has(r'(?s)(?:Anthropic|McCandlish).{0,180}(?:announced|disclosed|company[- ]reported).{0,160}(?:pretraining|training changes)|(?:pretraining|training changes).{0,120}(?:company[- ]reported|according to Anthropic)'):
        return ctx.fail('framing', q, 'Attribute the policy and training changes to Anthropic’s announcement.')
    return ctx.require('framing', r'Company-reported policy and training announcement by Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
