import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-workflow-inversion', 'artifact': 'episode', 'type': 'comparison', 'story': 'Public review', 'quote': 'This week inverted that workflow.'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'the fix is now being worked out in rooms we aren.t in'), 'The source contrasts public scrutiny and private coordination; an industry-wide workflow inversion is interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
