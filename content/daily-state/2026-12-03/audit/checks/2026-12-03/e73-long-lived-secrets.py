import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-long-lived-secrets', 'artifact': 'episode', 'type': 'attribution', 'story': 'Vox audit prompt', 'quote': 'prioritizes long-lived secrets'}


def check(ctx):
    return ctx.require('voxyz_ai', r'Put long-lived secrets first')


if __name__ == '__main__':
    run_cli(CLAIM, check)
