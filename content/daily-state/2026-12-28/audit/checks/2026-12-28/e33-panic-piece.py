import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-panic-piece', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'LiteLoaderCC stressed its report was not a panic piece'}


def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC, whose findings started the row, was more careful', r'It said its report was .not a panic piece')


if __name__ == '__main__':
    run_cli(CLAIM, check)
