import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-bash-timeouts', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'one bash shell where the model picks its own timeouts'}


def check(ctx):
    return ctx.require('freehand', r'exposes a single function tool—bash', r'it sets execution duration per command')


if __name__ == '__main__':
    run_cli(CLAIM, check)
