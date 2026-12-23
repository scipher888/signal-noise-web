import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-unattributed-patent-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'before university labs touch a bench'}


def check(ctx):
    q = ctx.find('r0ck3t23', r'Before a single university lab touched a bench.*patent applications')
    if q:
        return ctx.fail('r0ck3t23', q, 'The timing is a commentator allegation, not independently established.')
    return ctx.need('r0ck3t23', None, 'Timing evidence not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
