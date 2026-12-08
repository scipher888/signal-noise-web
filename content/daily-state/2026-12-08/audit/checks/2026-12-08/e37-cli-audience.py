import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-cli-audience', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Hono release', 'quote': 'a command-line runner built for coding agents'}


def check(ctx):
    return ctx.require('hono', r'Hono CLI is a command-line tool made for coding agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
