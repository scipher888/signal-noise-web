import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-company-guest-case', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude science backlash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-published guest case study by UC Berkeley Prof\. Ben Safdi')
    present = ctx.art_has(r'guest (?:post|case study)') and ctx.art_has(r'Anthropic.{0,90}(?:showcas|highlight|publish|guest)|guest (?:post|case study).{0,80}(?:Anthropic|Safdi)')
    return ctx.ok('framing', q) if present else ctx.fail('framing', q, 'Identify the physics story as a company-published guest case study.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
