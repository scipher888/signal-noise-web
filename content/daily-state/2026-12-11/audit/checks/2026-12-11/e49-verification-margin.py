import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-verification-margin', 'artifact': 'episode', 'type': 'opinion', 'story': 'Model Seven evaluation', 'quote': 'When a lab speeds up research with AI and grades safety with AI behind redactions, outsiders cannot verify the margin.'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'this report does not achieve ‘transparency about evidence’'), 'Editorial inference about what outsiders can verify.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
