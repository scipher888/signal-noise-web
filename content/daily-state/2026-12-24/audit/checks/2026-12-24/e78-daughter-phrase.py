import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-daughter-phrase', 'artifact': 'episode', 'type': 'quote', 'story': 'EIM-1 retrospective', 'quote': 'their daughter'}


def check(ctx):
    return ctx.require('openai22', r'The agents collectively called these models their [“"]daughter[”"]')


if __name__ == '__main__':
    run_cli(CLAIM, check)
