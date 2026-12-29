import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-vendor-admission', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'admitted the code was broader than needed'}


def check(ctx):
    return ctx.require('anthropic', r'this code was broader than the test required')


if __name__ == '__main__':
    run_cli(CLAIM, check)
