import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-two-x-concerns', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'developers on X flagged two real catches'}


def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    return ctx.need('btaylor2', q, 'Replies raise distinct concerns, but developer identity and whether the concerns are established defects are not demonstrated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
