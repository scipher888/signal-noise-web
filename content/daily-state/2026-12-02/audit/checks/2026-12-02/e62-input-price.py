import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-input-price', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'one dollar per million input tokens'}


def check(ctx):
    return ctx.require('amazon', r'Ergo is priced at \$1 per million input tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
