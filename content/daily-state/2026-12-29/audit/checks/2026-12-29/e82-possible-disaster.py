import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-possible-disaster', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed', 'quote': 'possible twenty twenty-seven AI Chernobyl'}


def check(ctx):
    return ctx.require('snowden', r'In 2027, we might have the equivalent of Chernobyl')


if __name__ == '__main__':
    run_cli(CLAIM, check)
