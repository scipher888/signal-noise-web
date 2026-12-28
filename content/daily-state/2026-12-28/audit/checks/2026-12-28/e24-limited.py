import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-limited', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'limited test'}


def check(ctx):
    return ctx.require('claude2', r'limited test on select Claude Desktop accounts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
