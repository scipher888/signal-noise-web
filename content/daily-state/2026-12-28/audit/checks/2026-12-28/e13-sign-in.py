import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-sign-in', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'shortly after sign-in'}


def check(ctx):
    return ctx.require('claude2', r'roughly 30 seconds after sign-in', r'The server replied with.*670-byte grant')


if __name__ == '__main__':
    run_cli(CLAIM, check)
