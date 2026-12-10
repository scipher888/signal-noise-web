import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI resource use', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported technical analysis')
    if not ctx.art_has(r'\bcompany[- ]reported\b'):
        return ctx.fail('framing', q, 'Disclose that the study is company-reported.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
