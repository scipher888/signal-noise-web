import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-offline', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'Run offline'}


def check(ctx):
    return ctx.require('claude', r'The developers ran the code offline on a Windows PC')


if __name__ == '__main__':
    run_cli(CLAIM, check)
