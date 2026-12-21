import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-company-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'keeping compute multipliers in-house prevents runaway risks, bioweapons, and foreign catch-up while allowing general coding and non-language machine learning'}


def check(ctx):
    q = ctx.find('anthropic', r'Anthropic argued that enough compute multipliers would allow dangerous models')
    return ctx.fail('anthropic', q, 'The cited rationale is about reducing proliferation risks, not guaranteeing prevention; the supplied reporting gives specific allowed applications, not a blanket general-coding exemption.') if q else ctx.need('anthropic', None, 'Check rationale and exemptions separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
