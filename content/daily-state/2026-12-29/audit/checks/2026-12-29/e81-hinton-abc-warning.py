import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-hinton-abc-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': "Geoffrey Hinton warned on ABC News's This Week of a possible twenty twenty-seven AI Chernobyl"}


def check(ctx):
    return ctx.require('snowden', r'The Nobel laureate told ABC News on Sunday', r'In 2027, we might have the equivalent of Chernobyl.*Hinton told George Stephanopoulos on This Week')


if __name__ == '__main__':
    run_cli(CLAIM, check)
