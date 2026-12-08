import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-server-free-cli', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hono v5 release', 'quote': 'server-free CLI for coding agents'}


def check(ctx):
    return ctx.require('hono', r'Hono CLI is a command-line tool made for coding agents', r'It loads your Hono app directly, so an agent can check the app without starting a server')


if __name__ == '__main__':
    run_cli(CLAIM, check)
