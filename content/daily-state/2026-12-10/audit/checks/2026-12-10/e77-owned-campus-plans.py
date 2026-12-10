import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-owned-campus-plans', 'artifact': 'episode', 'type': 'attribution', 'story': 'Campus commitments', 'quote': 'OpenAI says future owned campuses will publish custom water plans and actual usage'}


def check(ctx):
    q = ctx.find('openai', r'every future data center we own and operate will have a custom water plan, and we.ll report the actual amount of water we use publicly')
    if q:
        return ctx.fail('openai', q, 'OpenAI promises to have plans and publish usage, not to publish the plans; the commitment is for sites it owns and operates.')
    return ctx.need('openai', None, 'Commitment wording not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
