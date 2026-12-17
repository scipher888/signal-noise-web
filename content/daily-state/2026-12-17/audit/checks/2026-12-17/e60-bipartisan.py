import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-bipartisan', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'bipartisan TRACE Act'}


def check(ctx):
    return ctx.require('trace', r'newly introduced bipartisan TRACE Act')


if __name__ == '__main__':
    run_cli(CLAIM, check)
