import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-sandboxes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'labs cite added sandboxes since summer'}


def check(ctx):
    q = ctx.find('four', r'Since the summer hacks, frontier companies have worked to build basic cybersecurity sandbox controls and monitoring')
    return ctx.fail('four', q, 'Reporting on work to build controls does not establish completed additions or that labs themselves cited them.') if q else ctx.need('four', None, 'Verify lab statements and implementation status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
