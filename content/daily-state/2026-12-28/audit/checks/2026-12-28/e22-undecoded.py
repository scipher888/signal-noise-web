import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-undecoded', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'researchers could not decode every command'}


def check(ctx):
    return ctx.require('claude', r'They found no query for chat text, although they could not decode every command')


if __name__ == '__main__':
    run_cli(CLAIM, check)
