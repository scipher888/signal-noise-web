import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-changed-windows', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'Between rebuilds, it appends changed windows and short receipts so prompt caches still hit'}


def check(ctx):
    return ctx.require('bottega', r'between rebuilds, each step adds only the windows that changed and a\s+one-line note of what was done, so the provider.s cache reads the rest')


if __name__ == '__main__':
    run_cli(CLAIM, check)
