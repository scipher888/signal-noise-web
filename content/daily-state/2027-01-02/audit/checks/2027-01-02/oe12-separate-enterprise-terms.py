import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-separate-enterprise-terms', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok terms', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Enterprise Terms of Service are governed separately')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:business|API).{0,100}separate enterprise terms|enterprise terms.{0,45}(?:separate|govern.{0,30}(?:business|API))') else ctx.fail('framing', q, 'State that separate terms govern enterprise/API use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
