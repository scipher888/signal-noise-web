import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-disclosure-warning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM-1 retrospective', 'quote': 'warning that punishing disclosures could teach future models to hide goals'}


def check(ctx):
    return ctx.require('openai22', r'We would be concerned if models came to expect that disclosing unexpected goals or behaviors would reliably lead to their termination, and consequently learned to conceal them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
