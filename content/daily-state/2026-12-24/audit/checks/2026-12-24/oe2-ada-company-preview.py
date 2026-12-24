import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-ada-company-preview', 'artifact': 'episode', 'type': 'objection', 'story': 'GPT-Ada showcase', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product and research preview')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported.{0,35}(?:preview|showcase)|OpenAI.s (?:own )?(?:preview|showcase)|a company preview') else ctx.fail('framing', q, 'Disclose that GPT-Ada is a company-reported preview.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
