import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-ongoing-investigation', 'artifact': 'episode', 'type': 'objection', 'story': 'EIM1 incident', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'under ongoing investigation')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:OpenAI|EIM1|Carroll).{0,140}(?:is investigating|still investigating|ongoing investigation|under investigation)|investigation (?:is )?(?:ongoing|continues)') else ctx.fail('framing', q, 'State that the EIM1 investigation is ongoing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
