import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-company-preprint', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'company-reported preprint'}


def check(ctx):
    return ctx.require('openai', r'Read the preprint') if ctx.find('framing', r'Company-reported benchmark with Ligo Biosciences') else ctx.need('framing', None, 'Check company attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
