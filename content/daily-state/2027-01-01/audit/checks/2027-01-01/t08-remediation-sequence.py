import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-remediation-sequence', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Git diff uploads', 'quote': 'OpenAI confirmed as a June bug before disabling the feature and deleting stored diffs'}


def check(ctx):
    q = ctx.find('spacexsi2', r'disabled the feature, began permanently deleting all unintended server-stored diffs')
    return ctx.fail('spacexsi2', q, 'The reporting establishes disablement and the start of deletion, not completed deletion or the claimed sequence after public confirmation.') if q else ctx.need('spacexsi2', None, 'Verify the remediation chronology.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
