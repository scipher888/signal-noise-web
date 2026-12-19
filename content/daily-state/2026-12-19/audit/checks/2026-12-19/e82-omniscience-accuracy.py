import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-omniscience-accuracy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Muse Glimmer 1.5', 'quote': 'AA-Omniscience accuracy falling from twenty-eight to twenty-one percent'}


def check(ctx):
    return ctx.require('artificialanlys2', r'AA-Omniscience accuracy falls from 28% to 21%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
