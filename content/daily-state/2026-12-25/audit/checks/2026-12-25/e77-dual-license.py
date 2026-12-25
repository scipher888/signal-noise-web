import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-dual-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'under MIT and CC0 licenses'}


def check(ctx):
    return ctx.require('anthropic2', r'The contents are dual-licensed under MIT or CC0 1\.0', note='Alternative licenses; third-party material keeps its own license.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
