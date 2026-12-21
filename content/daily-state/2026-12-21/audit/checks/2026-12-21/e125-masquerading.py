import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-masquerading', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'tag-rescaling edits masquerading as reasoning'}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'WSP functions as a format and termination repair'), 'The paper distinguishes repair from content improvements; “masquerading” is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
