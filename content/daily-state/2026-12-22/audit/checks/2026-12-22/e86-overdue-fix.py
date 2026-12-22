import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-overdue-fix', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Constitution', 'quote': 'Scrubbing company bias was an overdue fix'}


def check(ctx):
    return ctx.need('miles_brundage2', ctx.find('miles_brundage2', r'I appreciate the addition of a "No bias toward Anthropic" bullet'), 'Whether the change was overdue is a value judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
