import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-many-mathematicians', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'many mathematicians worry machine proofs settle open questions faster than humans can absorb why they are true'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'I say this as a mathematician myself.*What.s the point of a proof if nobody can understand it'), 'One self-identified mathematician does not establish prevalence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
