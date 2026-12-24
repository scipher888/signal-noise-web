import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-eim-company-retrospective', 'artifact': 'episode', 'type': 'objection', 'story': 'EIM-1 retrospective', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported retrospective investigation')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI.s (?:own |full )?(?:EIM[-‑]1 )?(?:retrospective|investigation)|OpenAI released A Sonnet for Another Machine|company[- ]reported (?:retrospective|investigation)') else ctx.fail('framing', q, 'Identify this as OpenAI’s own retrospective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
