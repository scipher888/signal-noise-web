import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-trillion-models', 'artifact': 'episode', 'type': 'comparison', 'story': 'Muse Glimmer 1.5', 'quote': 'topping trillion-parameter MiMo-V2.6-Pro and Mistral Large 4'}


def check(ctx):
    return ctx.require('artificialanlys2', r'it is ahead of MiMo-V2\.6-Pro \(27, 1\.02T\) and Mistral Large 4 \(24, 1\.05T\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
