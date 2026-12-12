import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-eleven-losses', 'artifact': 'episode', 'type': 'number', 'story': 'Blood on the Clocktower', 'quote': 'all-model evil teams lost all eleven games'}


def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games')


if __name__ == '__main__':
    run_cli(CLAIM, check)
