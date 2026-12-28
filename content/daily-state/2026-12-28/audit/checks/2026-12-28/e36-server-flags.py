import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-server-flags', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'server flags govern activation'}


def check(ctx):
    return ctx.require('claude2', r'server-side feature flags, login types, enterprise policies, and geography govern whether a check triggers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
