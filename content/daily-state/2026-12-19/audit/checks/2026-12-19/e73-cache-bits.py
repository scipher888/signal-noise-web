import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-cache-bits', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'four-bit cache quantization'}


def check(ctx):
    return ctx.require('michaelgannotti', r'Using 4-bit KV-cache quantization, Meta.s INT4 checkpoint')


if __name__ == '__main__':
    run_cli(CLAIM, check)
