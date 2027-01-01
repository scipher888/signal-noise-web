import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-active-parameters', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'activating fifty-two point eight billion parameters per token'}


def check(ctx):
    return ctx.require('river', r'activates 52\.8B parameters per token')


if __name__ == '__main__':
    run_cli(CLAIM, check)
