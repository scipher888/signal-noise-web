import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-four-debates', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': "Today's feeds center on four debates"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY: OpenAI discloses'), 'The scan selects stories; it does not establish what dominated the feeds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
