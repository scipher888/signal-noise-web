import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-procurement-handoffs', 'artifact': 'episode', 'type': 'attribution', 'story': 'Workflow Handoffs', 'quote': 'In procurement, one purchase crosses budget owners, finance, legal, operations, and suppliers'}


def check(ctx):
    return ctx.require('emollick', r'One purchase touches the budget owner, finance, legal, operations and the supplier')


if __name__ == '__main__':
    run_cli(CLAIM, check)
