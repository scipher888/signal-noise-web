import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-deletion-sequence', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Git diff uploads', 'quote': 'before disabling the feature and deleting stored diffs'}


def check(ctx):
    q = ctx.find('spacexsi2', r'disabled the feature, began permanently deleting all unintended server-stored diffs')
    return ctx.fail('spacexsi2', q, 'The source does not establish the claimed ordering, and says deletion began.') if q else ctx.need('spacexsi2', None, 'Verify ordering and deletion status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
