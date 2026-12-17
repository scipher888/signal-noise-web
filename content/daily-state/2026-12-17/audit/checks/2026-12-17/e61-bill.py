import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-bill', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'House Bill 11301'}


def check(ctx):
    return ctx.require('trace', r'TRACE Act \(H\.R\.\s*11301\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
