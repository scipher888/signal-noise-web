import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-heavy-tail', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Interpreting estimates', 'quote': 'focusing only on medians hides the heavy tail of multi-step coding and reasoning tasks'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'a small share of long, demanding jobs'), 'The source supports a high-use tail and gives examples, but does not establish its composition by task category.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
