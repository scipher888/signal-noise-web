import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-overdue-note', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic privacy', 'quote': "Rahul Patil's candid note was overdue"}


def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'we were too slow in our communication'), 'Candor and whether the note was overdue are judgments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
