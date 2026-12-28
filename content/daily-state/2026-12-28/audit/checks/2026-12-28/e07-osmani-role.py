import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-osmani-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Anthropic engineer Addy Osmani'}


def check(ctx):
    return ctx.require('claude2', r'Anthropic engineer Addy Osmani confirmed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
