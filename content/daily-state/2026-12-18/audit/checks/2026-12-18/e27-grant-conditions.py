import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-grant-conditions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'grant applicants must use Claude Enterprise or Team plans and publish results within six months'}


def check(ctx):
    q = ctx.find('claude', r'we ask that grantees share their results publicly—including null results—within six months')
    return ctx.fail('claude', q, 'The source describes a request to grantees, not a mandatory publication condition for applicants; it requires access to a qualifying plan.') if q else ctx.need('claude', None, 'Need the actual publication and access terms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
