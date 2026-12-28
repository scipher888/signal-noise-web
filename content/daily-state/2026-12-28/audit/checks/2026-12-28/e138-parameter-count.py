import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e138-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'twenty-seven-billion-parameter models'}


def check(ctx):
    return ctx.require('riemann', r'fine-tuned Qwen3\.8-27B model', note='27B is the model’s nominal size designation, not an exact parameter census.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
