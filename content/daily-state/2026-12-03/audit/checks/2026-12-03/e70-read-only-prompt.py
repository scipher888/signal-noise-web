import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-read-only-prompt', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Vox audit prompt', 'quote': 'read-only prompt'}


def check(ctx):
    return ctx.require('voxyz_ai', r'\bRead-only\.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
