import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-no-turf-battles', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Organizational Agents', 'quote': 'without human turf battles'}


def check(ctx):
    q = ctx.find('mollick', r'They still have to resolve conflicting plans and fit their work together, but they do not have human careers, status, and departmental interests at stake')
    if q:
        return ctx.fail('mollick', q, 'The essay distinguishes agent conflicts from human incentives; it does not report that the project ran without turf battles.')
    return ctx.need('mollick', None, 'Look for an observation about conflict in the project itself.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
