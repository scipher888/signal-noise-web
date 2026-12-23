import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-unattributed-patent-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'filing patent applications on eight Claude-generated biology conjectures before university labs touch a bench'}


def check(ctx):
    q = ctx.find('r0ck3t23', r'Before a single university lab touched a bench.*patent applications covering 8')
    if q:
        return ctx.fail('r0ck3t23', q, 'Do not restate the sole commentator allegation as an established fact.')
    return ctx.need('r0ck3t23', None, 'Patent evidence not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
