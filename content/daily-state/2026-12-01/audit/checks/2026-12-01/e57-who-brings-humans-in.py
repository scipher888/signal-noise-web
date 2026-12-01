import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-who-brings-humans-in', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': 'facilitator and auditor agents bring humans in at key moments'}


def check(ctx):
    q = ctx.find('mollick', r'We could also add a facilitator, whose job is to decide when to bring in a person')
    if q and ctx.find('mollick', r'an auditor with an organizational point-of-view.*watching for bad behavior'):
        return ctx.fail('mollick', q, 'In the proposal, the facilitator decides when to involve a person; the auditor watches for bad behavior.')
    return ctx.need('mollick', q, 'Verify the role assigned to each agent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
