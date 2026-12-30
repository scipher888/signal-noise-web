import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-brundage-title', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Former OpenAI policy head Miles Brundage'}


def check(ctx):
    q = ctx.find('miles_brundage', r'former OpenAI head of policy research')
    return ctx.fail('miles_brundage', q, 'Head of policy research is narrower than head of policy.') if q else ctx.need('miles_brundage', None, 'Verify the exact former title.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
