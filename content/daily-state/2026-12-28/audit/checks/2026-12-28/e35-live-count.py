import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-live-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'twenty-six checks'}


def check(ctx):
    return ctx.require('claude', r'server asked for 26 checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
