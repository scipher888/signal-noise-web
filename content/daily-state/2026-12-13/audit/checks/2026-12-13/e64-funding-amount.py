import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-funding-amount', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'forty million dollars'}


def check(ctx):
    return ctx.require('impidev', r'bringing its stated support to \$40 million')


if __name__ == '__main__':
    run_cli(CLAIM, check)
