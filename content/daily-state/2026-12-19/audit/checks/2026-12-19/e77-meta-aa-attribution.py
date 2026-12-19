import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-meta-aa-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Artificial Analysis scores it thirty-one on Intelligence Index five point one'}


def check(ctx):
    return ctx.require('artificialanlys2', r'@ArtificialAnlys: Meta.s Muse Glimmer 1\.5 scores 31 on the Artificial Analysis Intelligence Index v5\.1')


if __name__ == '__main__':
    run_cli(CLAIM, check)
