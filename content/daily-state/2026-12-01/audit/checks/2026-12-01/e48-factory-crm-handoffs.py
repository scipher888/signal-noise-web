import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-factory-crm-handoffs', 'artifact': 'episode', 'type': 'comparison', 'story': 'Workflow Handoffs', 'quote': 'On a factory floor or in a CRM, making one laptop faster leaves messy handoffs intact'}


def check(ctx):
    q = ctx.find('emollick', r'Until AI sits inside those handoffs instead of on one person.s laptop, the gains stay personal')
    return ctx.need('emollick', q, 'The factory reply supports the laptop comparison; the CRM reply addresses existing permissions, not the same handoff outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
