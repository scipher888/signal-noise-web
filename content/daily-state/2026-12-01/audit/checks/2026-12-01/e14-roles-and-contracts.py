import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-roles-and-contracts', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Work', 'quote': 'Both point toward redesigning the medium around shared work: clear roles and handoffs for teams, and formal contracts for code'}


def check(ctx):
    q = ctx.find('btaylor', r'The atomic unit of a Truss package is a contract')
    return ctx.need('btaylor', q, 'The common framing is editorial synthesis, not a joint source claim; review whether the analogy is fair.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
