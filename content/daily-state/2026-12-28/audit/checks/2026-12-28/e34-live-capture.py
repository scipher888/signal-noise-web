import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-live-capture', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'a live capture saw twenty-six checks'}


def check(ctx):
    return ctx.require('claude', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
