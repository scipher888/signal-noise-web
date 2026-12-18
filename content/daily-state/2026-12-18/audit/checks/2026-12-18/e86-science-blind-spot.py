import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-science-blind-spot', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': "requiring labs to publish null results within six months fixes one of science's oldest blind spots"}


def check(ctx):
    q = ctx.find('claude', r'we ask that grantees share their results publicly—including null results—within six months')
    return ctx.fail('claude', q, 'The factual premise overstates a request as a requirement; the claimed benefit is opinion.') if q else ctx.need('claude', None, 'The claimed benefit is an opinion; the premise requires source review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
