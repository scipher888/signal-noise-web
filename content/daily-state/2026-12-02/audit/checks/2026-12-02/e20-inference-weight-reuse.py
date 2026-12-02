import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-inference-weight-reuse', 'artifact': 'episode', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'reuses those exact weights for inference'}


def check(ctx):
    return ctx.require('pocketrl', r'The same 16-bit weights are used for inference')


if __name__ == '__main__':
    run_cli(CLAIM, check)
