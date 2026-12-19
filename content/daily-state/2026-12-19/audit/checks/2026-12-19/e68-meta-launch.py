import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-meta-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Meta released Muse Glimmer 1.5'}


def check(ctx):
    return ctx.require('artificialanlys2', r'@AIatMeta.s Muse Glimmer 1\.5 is a 30B open weights model released under Apache 2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
