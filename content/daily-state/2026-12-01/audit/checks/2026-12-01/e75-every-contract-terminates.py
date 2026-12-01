import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-every-contract-terminates', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'Every Truss package starts with a contract defining return behavior, termination, and allowed memory reads and writes'}


def check(ctx):
    q = ctx.find('btaylor', r'A contract specifies data structures and functions along with their formally verified behaviors, including what they return, what memory they can access, and what state they can change')
    if q and ctx.find('btaylor', r'\bterminates\b'):
        return ctx.fail('btaylor', q, 'The general description does not require a termination clause in every contract; the example’s terminates clause does not establish that universal rule.')
    return ctx.need('btaylor', q, 'Verify whether all the listed fields are required in every package contract.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
