import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-billion-mix', 'artifact': 'episode', 'type': 'number', 'story': 'Electricity at scale', 'quote': 'a billion queries with that mix'}


def check(ctx):
    return ctx.require('openai', r'A hypothetical one billion queries, with the same mix as our study')


if __name__ == '__main__':
    run_cli(CLAIM, check)
