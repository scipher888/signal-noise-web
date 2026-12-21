import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-company-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'EIM1 training disclosure', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-published preliminary incident report')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:OpenAI.{0,90}(?:published|report(?:ed)?|disclos\w*|said|says)|company[- ](?:reported|published))') else ctx.fail('framing', q, 'Attribute the disclosure to OpenAI.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
