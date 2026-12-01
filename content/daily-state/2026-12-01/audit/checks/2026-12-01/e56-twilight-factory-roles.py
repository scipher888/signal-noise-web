import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-twilight-factory-roles', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': 'he prefers twilight factories where facilitator and auditor agents bring humans in at key moments'}


def check(ctx):
    q = ctx.find('mollick', r'an auditor with an organizational point-of-view, something like a superego for the swarm, watching for bad behavior')
    if q:
        return ctx.fail('mollick', q, 'Mollick advocates twilight factories but proposes the auditor to watch for bad behavior, not to bring humans in.')
    return ctx.need('mollick', None, 'Check the twilight-factory proposal and the distinct role assignments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
