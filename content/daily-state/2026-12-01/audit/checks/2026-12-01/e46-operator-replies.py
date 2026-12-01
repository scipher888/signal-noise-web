import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-operator-replies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Workflow Handoffs', 'quote': 'Operators replying on X echoed that gap on the ground'}


def check(ctx):
    q = ctx.find('emollick', r'We hit this building an AI assistant inside a CRM')
    if q and ctx.find('emollick', r'The same gap shows up on a factory floor'):
        return ctx.ok('emollick', q, 'The replies describe operational examples in their own words; identities and outcomes are not independently verified.')
    return ctx.need('emollick', q, 'Verify that the X replies describe the gap in operational settings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
