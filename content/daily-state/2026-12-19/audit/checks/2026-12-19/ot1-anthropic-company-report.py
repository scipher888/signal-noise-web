import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-anthropic-company-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic pretraining restrictions', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported policy and training announcement by Anthropic')
    if not ctx.art_has(r'(?s)(?:Anthropic|McCandlish).{0,60}(?:announced|said|disclosed|company[- ]reported).{0,180}(?:pretraining|public gains)|(?:policy|training changes).{0,90}(?:company[- ]reported|according to Anthropic)'):
        return ctx.fail('framing', q, 'Identify Anthropic as the source of its policy and training announcement.')
    return ctx.require('framing', r'Company-reported policy and training announcement by Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
