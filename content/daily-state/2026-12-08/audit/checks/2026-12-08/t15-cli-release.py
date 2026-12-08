import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-cli-release', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Hono v5 release', 'quote': 'shipped a server-free CLI for coding agents'}


def check(ctx):
    return ctx.require('hono', r'With v5 we release the tools.*Hono CLI 1\.0', r'Hono CLI is a command-line tool made for coding agents', r'It loads your Hono app directly, so an agent can check the app without starting a server')


if __name__ == '__main__':
    run_cli(CLAIM, check)
